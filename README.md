<img src="brand/header.webp" width="100%" alt="Aid worker security: local staff carry the risk. 89% of aid workers affected were national staff.">

# Who Protects the Protectors? — Humanitarian Aid Worker Security Analysis

Security incidents against humanitarian aid workers, 1997–2024.

<a href="https://app.powerbi.com/view?r=eyJrIjoiZDk4ZmI5ZDYtZTgyNy00YjkyLWJlNDAtNWI1NTg5YzI1NzBjIiwidCI6ImJiYjhjYzEzLTBkOTctNDY1Ny04YTk2LTc2Y2Y5MmRkNzUyOSJ9"><img src="brand/button-live-dashboard.png" width="260" alt="Open the live Power BI dashboard"></a>

[![Field Journal dashboard design: trend, countries, attack types and organisations](design/field_journal_design.png)](https://app.powerbi.com/view?r=eyJrIjoiZDk4ZmI5ZDYtZTgyNy00YjkyLWJlNDAtNWI1NTg5YzI1NzBjIiwidCI6ImJiYjhjYzEzLTBkOTctNDY1Ny04YTk2LTc2Y2Y5MmRkNzUyOSJ9)

- **Dataset:** [Aid Worker Security Incidents 1997–2024](https://www.kaggle.com/) (Kaggle, CC0), sourced from the Aid Worker Security Database (AWSD). 4,153 incidents × 43 columns, spanning 94 countries/territories.
- **Tools:** SQL (SQLite) for cleaning and analysis, Python for loading and chart generation, Power BI for the dashboard.

## Headline findings

- **4,153** security incidents · **7,852** aid workers affected · **2,871** killed · **89%** were national staff
- **Violence is rising.** The last six years (2019–2024) hold 38% of all incidents. 2023 was the worst year on record, with 595 aid workers affected and 280 killed.
- **Local staff carry the risk.** National staff are 89% of everyone affected and 92% of everyone killed.
- **Six crises dominate.** Afghanistan, South Sudan, Sudan, Syria, Somalia and the Occupied Palestinian Territory account for 57% of all aid workers affected.
- **The road is the most dangerous place.** 37% of victims were attacked on the road and 36% in ambushes.
- **Weapon type decides survival odds.** Kidnapping affects the most people (2,294) but kills 9% of them; shootings kill 59%; explosive weapons kill 52%.
- **Reporting gaps remain.** The perpetrator is unknown for 48% of victims and the motive for 45% of incidents.

![Aid workers affected and killed per year, 1997–2024](report/figures/fig1_trend.png)

![Aid workers affected and killed by type of attack](report/figures/fig3_attack.png)

## Data cleaning (SQL)

The raw CSV was loaded into SQLite with every column stored as text on import — so values were never silently altered (e.g. Namibia's ISO code "NA" staying intact instead of becoming a blank). All cleaning logic lives in one script (`scripts/02_clean_incidents.sql`), and every step logs what it found and fixed to a data-quality table (`data/clean/dq_log.csv`) — nothing was dropped silently.

## Repository structure

```
data/raw/      original Kaggle download (untouched)
data/clean/    cleaned fact/dimension tables + the full data-quality log
scripts/       Python load script + SQL cleaning and analysis queries + README figures
report/        full write-up (Aid_Worker_Security_Report.docx) + chart figures
design/        design exploration notes and the options overview
powerbi/       two finished Power BI report variants (see below)
```

## Power BI dashboards

Two finished design directions, both built on the same cleaned model:

- **B — Night Ops:** a dark, high-contrast operational briefing style.
- **C — Field Journal:** a lighter, editorial report style.

![Night Ops dashboard design: incidents, victims by staff type, map and attack heatmap](design/night_ops_design.png)

Open either `.pbip` file in Power BI Desktop to explore.

## Full report

The complete write-up — methodology, every cleaning step, and the full set of findings — is in [`report/Aid_Worker_Security_Report.docx`](report/Aid_Worker_Security_Report.docx).

Prepared November 2026

---

<a href="https://behaajumaa.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/mark-dark.svg"><img src="brand/mark-light.svg" width="28" alt="Behaa Jumaa logo"></picture></a>

**Behaa Jumaa**, data analyst. [Portfolio](https://behaajumaa.github.io/) · [LinkedIn](https://www.linkedin.com/in/behaa-jumaa/) · [More projects](https://github.com/Behaajumaa)
