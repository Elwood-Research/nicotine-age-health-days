import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt


STUDY_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = STUDY_DIR / "04-analysis" / "data"
OUT_TABLES = STUDY_DIR / "04-analysis" / "outputs" / "tables"
OUT_FIGS = STUDY_DIR / "04-analysis" / "outputs" / "figures"

NHANES_DATA = Path("Processed Data/Data")

YEARS = ["D", "E", "F", "G"]  # 2005-2012
N_CYCLES = len(YEARS)


def read_cycle(prefix: str, year: str, usecols: list[str]) -> pd.DataFrame:
    fp = NHANES_DATA / f"{prefix}_{year}.csv"
    df = pd.read_csv(fp, usecols=usecols, low_memory=False)
    df["cycle"] = year
    return df


def to_num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s, errors="coerce")


def recode_yes_no(x: pd.Series) -> pd.Series:
    # NHANES convention for many yes/no items: 1=Yes, 2=No, 7=Refused, 9=Don't know
    x = to_num(x)
    out = pd.Series(np.nan, index=x.index, dtype="float")
    out[x == 1] = 1.0
    out[x == 2] = 0.0
    return out


def recode_unhealthy_days(x: pd.Series) -> pd.Series:
    x = to_num(x)
    x = x.where(~x.isin([77, 99]))
    x = x.where((x >= 0) & (x <= 30))
    return x


def zscore_filter(df: pd.DataFrame, cols: list[str], zmax: float = 4.0) -> tuple[pd.DataFrame, dict]:
    mask = pd.Series(True, index=df.index)
    details = {}
    for c in cols:
        v = to_num(df[c])
        mu = v.mean(skipna=True)
        sd = v.std(skipna=True)
        if sd == 0 or np.isnan(sd):
            details[c] = {"removed": 0, "mean": float(mu) if pd.notna(mu) else None, "sd": float(sd) if pd.notna(sd) else None}
            continue
        z = (v - mu) / sd
        bad = z.abs() > zmax
        details[c] = {"removed": int(bad.sum()), "mean": float(mu), "sd": float(sd)}
        mask &= ~bad
    return df.loc[mask].copy(), details


def weighted_prop(series: pd.Series, weights: pd.Series) -> pd.Series:
    w = to_num(weights)
    s = series
    ok = s.notna() & w.notna() & (w > 0)
    if ok.sum() == 0:
        return pd.Series(dtype=float)
    tmp = pd.DataFrame({"s": s[ok], "w": w[ok]})
    wsum = tmp.groupby("s")["w"].sum()
    return wsum / wsum.sum()


def drop_small_levels(df: pd.DataFrame, col: str, weight_col: str, min_prop: float = 0.05) -> tuple[pd.DataFrame, dict]:
    props = weighted_prop(df[col], df[weight_col])
    keep = props[props >= min_prop].index
    before = len(df)
    out = df[df[col].isin(keep)].copy()
    return out, {
        "col": col,
        "kept_levels": [str(x) for x in list(keep)],
        "dropped_levels": [str(x) for x in list(props[props < min_prop].index)],
        "removed_n": int(before - len(out)),
    }


def weighted_mean_se(x: pd.Series, w: pd.Series) -> tuple[float, float]:
    x = to_num(x)
    w = to_num(w)
    ok = x.notna() & w.notna() & (w > 0)
    x = x[ok].to_numpy()
    w = w[ok].to_numpy()
    if len(x) == 0:
        return np.nan, np.nan
    mu = np.average(x, weights=w)
    # Kish effective sample size for an approximate SE
    n_eff = (w.sum() ** 2) / (np.sum(w ** 2))
    var = np.average((x - mu) ** 2, weights=w)
    se = np.sqrt(var / n_eff) if n_eff > 0 else np.nan
    return float(mu), float(se)


def make_dirs() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    OUT_TABLES.mkdir(parents=True, exist_ok=True)
    OUT_FIGS.mkdir(parents=True, exist_ok=True)


def prep_data() -> tuple[pd.DataFrame, dict]:
    strobe = {"cycles": YEARS, "n_cycles": N_CYCLES, "steps": []}

    demo_cols = [
        "SEQN",
        "SDDSRVYR",
        "RIAGENDR",
        "RIDAGEYR",
        "RIDRETH1",
        "DMDEDUC2",
        "DMDEDUC3",
        "INDFMPIR",
        "WTINT2YR",
        "SDMVPSU",
        "SDMVSTRA",
    ]
    hsq_cols = ["SEQN", "HSD010", "HSQ470", "HSQ480"]
    smqrtu_cols = ["SEQN", "SMQ680"]

    parts = []
    for y in YEARS:
        demo = read_cycle("DEMO", y, demo_cols)
        hsq = read_cycle("HSQ", y, hsq_cols)
        smqrtu = read_cycle("SMQRTU", y, smqrtu_cols)
        df = demo.merge(smqrtu, on="SEQN", how="left").merge(hsq, on="SEQN", how="left")
        parts.append(df)

    df = pd.concat(parts, ignore_index=True)
    strobe["steps"].append({"step": "Pooled DEMO merge base", "n": int(len(df))})

    # Coerce core numerics
    for c in ["RIDAGEYR", "INDFMPIR", "WTINT2YR", "SDMVPSU", "SDMVSTRA", "SDDSRVYR"]:
        df[c] = to_num(df[c])

    # Adult sample
    before = len(df)
    df = df[df["RIDAGEYR"].notna() & (df["RIDAGEYR"] >= 18)].copy()
    strobe["steps"].append({"step": "Age >= 18", "removed": int(before - len(df)), "n": int(len(df))})

    # Required survey design vars (interview weight)
    before = len(df)
    df = df[df["WTINT2YR"].notna() & (df["WTINT2YR"] > 0)].copy()
    df = df[df["SDMVPSU"].notna() & df["SDMVSTRA"].notna()].copy()
    strobe["steps"].append({"step": "Valid interview weight + PSU + stratum", "removed": int(before - len(df)), "n": int(len(df))})

    # Exposure
    df["nicotine_use"] = recode_yes_no(df["SMQ680"])
    before = len(df)
    df = df[df["nicotine_use"].notna()].copy()
    strobe["steps"].append({"step": "Non-missing nicotine use exposure", "removed": int(before - len(df)), "n": int(len(df))})

    # Outcomes
    df["phys_unhealthy_days"] = recode_unhealthy_days(df["HSQ470"])
    df["ment_unhealthy_days"] = recode_unhealthy_days(df["HSQ480"])

    # Covariates: harmonized education
    # DMDEDUC2 (20+): 1 <9th, 2 9-11, 3 HS/GED, 4 some college/AA, 5 college+, 7/9
    # DMDEDUC3 (6-19): 1 <=9th, 2 10-11, 3 HS/GED, 4 some college/AA, 5 college+, 7/9
    d2 = to_num(df["DMDEDUC2"]).where(~to_num(df["DMDEDUC2"]).isin([7, 9]))
    d3 = to_num(df["DMDEDUC3"]).where(~to_num(df["DMDEDUC3"]).isin([7, 9]))
    edu = np.where(df["RIDAGEYR"] >= 20, d2, d3)
    df["education"] = pd.Series(edu, index=df.index)

    # Keep only education codes 1-5
    df.loc[~df["education"].isin([1, 2, 3, 4, 5]), "education"] = np.nan

    for c in ["RIAGENDR", "RIDRETH1"]:
        df[c] = to_num(df[c])
        df.loc[df[c].isin([7, 9]), c] = np.nan

    before = len(df)
    df = df[df[["RIAGENDR", "RIDRETH1", "education", "INDFMPIR"]].notna().all(axis=1)].copy()
    strobe["steps"].append({"step": "Complete core covariates", "removed": int(before - len(df)), "n": int(len(df))})

    # Weight pooling
    df["weight"] = df["WTINT2YR"] / N_CYCLES

    # Drop small categories
    drop_logs = []
    df, log_race = drop_small_levels(df, "RIDRETH1", "weight", min_prop=0.05)
    drop_logs.append(log_race)
    df, log_edu = drop_small_levels(df, "education", "weight", min_prop=0.05)
    drop_logs.append(log_edu)
    strobe["steps"].append({"step": "Drop categorical levels with <5% weighted membership", "details": drop_logs, "n": int(len(df))})

    # Age centering
    age_mean, _ = weighted_mean_se(df["RIDAGEYR"], df["weight"])
    df["age_c"] = df["RIDAGEYR"] - age_mean
    strobe["age_center"] = age_mean

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_DIR / "analytic_base.csv", index=False)
    return df, strobe


def make_table1(df: pd.DataFrame) -> None:
    w = df["weight"]

    rows = []
    for group_val, group_label in [(0.0, "No"), (1.0, "Yes")]:
        sub = df[df["nicotine_use"] == group_val]
        ws = sub["weight"]
        age_mu, age_se = weighted_mean_se(sub["RIDAGEYR"], ws)
        pir_mu, pir_se = weighted_mean_se(sub["INDFMPIR"], ws)
        phys_mu, phys_se = weighted_mean_se(sub["phys_unhealthy_days"], ws)
        ment_mu, ment_se = weighted_mean_se(sub["ment_unhealthy_days"], ws)
        rows.append(
            {
                "Nicotine use (past 5 days)": group_label,
                "Weighted N (sum of weights)": ws.sum(),
                "Age, mean (SE)": f"{age_mu:.1f} ({age_se:.1f})",
                "Poverty income ratio, mean (SE)": f"{pir_mu:.2f} ({pir_se:.2f})",
                "Physically unhealthy days, mean (SE)": f"{phys_mu:.1f} ({phys_se:.1f})",
                "Mentally unhealthy days, mean (SE)": f"{ment_mu:.1f} ({ment_se:.1f})",
            }
        )

    t1 = pd.DataFrame(rows)
    t1.to_latex(OUT_TABLES / "table1_descriptives.tex", index=False, escape=False)


def fit_wls(df: pd.DataFrame, outcome: str) -> tuple[object, pd.DataFrame, dict]:
    model_df = df[[
        outcome,
        "nicotine_use",
        "age_c",
        "RIAGENDR",
        "RIDRETH1",
        "education",
        "INDFMPIR",
        "SDDSRVYR",
        "SDMVPSU",
        "weight",
    ]].copy()

    model_df = model_df[model_df[outcome].notna()].copy()
    model_df, outlier_details = zscore_filter(model_df, ["age_c", "INDFMPIR", outcome], zmax=4.0)

    # Treat survey cycle as categorical
    formula = (
        f"{outcome} ~ nicotine_use + age_c + nicotine_use:age_c + "
        "C(RIAGENDR) + C(RIDRETH1) + C(education) + INDFMPIR + C(SDDSRVYR)"
    )

    fit = smf.wls(formula, data=model_df, weights=model_df["weight"]).fit(
        cov_type="cluster", cov_kwds={"groups": model_df["SDMVPSU"]}
    )

    def pull(term: str) -> dict:
        b = fit.params.get(term, np.nan)
        se = fit.bse.get(term, np.nan)
        p = fit.pvalues.get(term, np.nan)
        lo = b - 1.96 * se
        hi = b + 1.96 * se
        return {"term": term, "beta": b, "se": se, "ci_low": lo, "ci_high": hi, "p": p}

    key_terms = ["nicotine_use", "age_c", "nicotine_use:age_c", "INDFMPIR"]
    res = pd.DataFrame([pull(t) for t in key_terms])
    meta = {"n": int(len(model_df)), "outlier_details": outlier_details}
    return fit, res, meta


def plot_predictions(fit, df: pd.DataFrame, outcome_label: str, out_path: Path) -> None:
    # Reference covariates: weighted mode for categorical covariates, weighted mean for PIR
    w = df["weight"]
    pir_mu, _ = weighted_mean_se(df["INDFMPIR"], w)

    def wmode(x):
        p = weighted_prop(x, w)
        return p.index[0] if len(p) else np.nan

    ref = {
        "RIAGENDR": wmode(df["RIAGENDR"]),
        "RIDRETH1": wmode(df["RIDRETH1"]),
        "education": wmode(df["education"]),
        "SDDSRVYR": wmode(df["SDDSRVYR"]),
        "INDFMPIR": pir_mu,
    }

    age_grid = np.linspace(df["RIDAGEYR"].min(), df["RIDAGEYR"].max(), 100)
    age_c_grid = age_grid - df["age_c"].add(df["RIDAGEYR"] - df["RIDAGEYR"]).mean()  # placeholder
    # age_c is already centered; reconstruct center used in df
    age_center = float(df["RIDAGEYR"].sub(df["age_c"]).mean())
    age_c_grid = age_grid - age_center

    plot_df = pd.DataFrame({
        "age_c": np.concatenate([age_c_grid, age_c_grid]),
        "nicotine_use": np.concatenate([np.zeros_like(age_grid), np.ones_like(age_grid)]),
    })
    for k, v in ref.items():
        plot_df[k] = v

    pred = fit.get_prediction(plot_df)
    sf = pred.summary_frame(alpha=0.05)
    plot_df["mean"] = sf["mean"].to_numpy()
    plot_df["mean_ci_low"] = sf["mean_ci_lower"].to_numpy()
    plot_df["mean_ci_high"] = sf["mean_ci_upper"].to_numpy()
    plot_df["age"] = plot_df["age_c"] + age_center

    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    for val, lab, color in [(0.0, "No recent nicotine use", "#1b4f72"), (1.0, "Recent nicotine use", "#b03a2e")]:
        sub = plot_df[plot_df["nicotine_use"] == val]
        ax.plot(sub["age"], sub["mean"], color=color, linewidth=2.2, label=lab)
        ax.fill_between(sub["age"], sub["mean_ci_low"], sub["mean_ci_high"], color=color, alpha=0.18, linewidth=0)

    ax.set_xlabel("Age (years)")
    ax.set_ylabel(outcome_label)
    ax.set_title(f"Predicted {outcome_label} by age and nicotine use")
    ax.legend(frameon=False)
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def draw_strobe(strobe: dict, out_path: Path) -> None:
    steps = strobe.get("steps", [])
    lines = []
    for s in steps:
        if "removed" in s:
            lines.append(f"{s['step']}: n = {s['n']:,} (excluded {s['removed']:,})")
        else:
            lines.append(f"{s['step']}: n = {s['n']:,}")

    fig, ax = plt.subplots(figsize=(10, 7))
    ax.axis("off")
    text = "STROBE Flow (analytic base)\n\n" + "\n".join(lines)
    ax.text(0.02, 0.98, text, va="top", ha="left", fontsize=11, family="monospace")
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def write_results_summary(strobe: dict, phys_res: pd.DataFrame, ment_res: pd.DataFrame, phys_meta: dict, ment_meta: dict) -> None:
    def fmt_row(dfres: pd.DataFrame, term: str) -> str:
        r = dfres[dfres["term"] == term].iloc[0]
        return f"beta={r['beta']:.3f} (95% CI {r['ci_low']:.3f}, {r['ci_high']:.3f}), p={r['p']:.3g}"

    out = []
    out.append("# Results Summary\n")
    out.append("## Analytic sample\n")
    out.append(f"- Cycles pooled: {', '.join(strobe['cycles'])} (n_cycles={strobe['n_cycles']})")
    out.append(f"- Analytic base (after exposure + covariates): n={strobe['steps'][-1]['n']:,}")
    out.append("")
    out.append("## Primary models (survey-weighted WLS with PSU-clustered SE)\n")
    out.append("### Physically unhealthy days\n")
    out.append(f"- Model n={phys_meta['n']:,}")
    out.append(f"- Nicotine main effect (at centered age): {fmt_row(phys_res, 'nicotine_use')}")
    out.append(f"- Age-by-nicotine interaction: {fmt_row(phys_res, 'nicotine_use:age_c')}")
    out.append("")
    out.append("### Mentally unhealthy days\n")
    out.append(f"- Model n={ment_meta['n']:,}")
    out.append(f"- Nicotine main effect (at centered age): {fmt_row(ment_res, 'nicotine_use')}")
    out.append(f"- Age-by-nicotine interaction: {fmt_row(ment_res, 'nicotine_use:age_c')}")
    out.append("")
    out.append("## Data quality rules applied\n")
    out.append("- Continuous outlier rule: removed observations with |z| > 4 for age, poverty income ratio, and the outcome within each outcome model.")
    out.append("- Categorical rule: excluded race/ethnicity and education levels with <5% weighted membership.")
    out.append("")

    (STUDY_DIR / "04-analysis" / "results_summary.md").write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    make_dirs()
    base, strobe = prep_data()

    # Save strobe counts
    (DATA_DIR / "strobe.json").write_text(json.dumps(strobe, indent=2), encoding="utf-8")

    # Descriptives
    make_table1(base)

    # Models
    phys_fit, phys_res, phys_meta = fit_wls(base, "phys_unhealthy_days")
    ment_fit, ment_res, ment_meta = fit_wls(base, "ment_unhealthy_days")

    term_map = {
        "nicotine_use": "Recent nicotine use (yes vs no)",
        "age_c": "Age (years, centered)",
        "nicotine_use:age_c": "Age-by-nicotine interaction",
        "INDFMPIR": "Poverty income ratio",
    }

    def fmt_table(dfres: pd.DataFrame) -> pd.DataFrame:
        out = dfres.copy()
        out["term"] = out["term"].map(term_map).fillna(out["term"])
        out = out.rename(
            columns={
                "term": "Term",
                "beta": "Estimate",
                "se": "SE",
                "ci_low": "95% CI (low)",
                "ci_high": "95% CI (high)",
                "p": "p-value",
            }
        )
        return out

    fmt_table(phys_res).to_latex(
        OUT_TABLES / "model_physical_key_terms.tex",
        index=False,
        escape=True,
        float_format="%.4f",
    )
    fmt_table(ment_res).to_latex(
        OUT_TABLES / "model_mental_key_terms.tex",
        index=False,
        escape=True,
        float_format="%.4f",
    )

    # Prediction figures (use model-specific data for centering reconstruction)
    plot_predictions(phys_fit, base, "Physically unhealthy days (past 30 days)", OUT_FIGS / "predicted_physical_unhealthy_days.png")
    plot_predictions(ment_fit, base, "Mentally unhealthy days (past 30 days)", OUT_FIGS / "predicted_mental_unhealthy_days.png")

    # STROBE
    draw_strobe(strobe, OUT_FIGS / "strobe_flow.png")

    # Results summary
    write_results_summary(strobe, phys_res, ment_res, phys_meta, ment_meta)


if __name__ == "__main__":
    main()
