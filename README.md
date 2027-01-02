
<p align="center">
  <img src="assets/banner.png" width="100%" alt="Polymath — an illustrated skeleton in a moonlit study. Time will tell. The work will remain.">
</p>

I am Arnav Patel, a first year undergraduate student in Artificial Intelligence and Machine Learning. My interests span numerical computation, scientific software, and intelligent systems.

My current work focuses on the implementation and validation of computational methods, with particular attention to numerical stability, algorithmic efficiency, and reproducibility.

[Portfolio](https://xiaoarnav.github.io/Protfolio/) · [Open source](#open-source) · [Projects](#projects) · [LinkedIn](https://www.linkedin.com/in/arnavpatel369/) · [DEV](https://dev.to/polymath_arnav)

## Open source

<a href="https://github.com/search?q=author%3AXiaoArnav+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/XiaoArnav/XiaoArnav/profile-stats/assets/stats-dark.svg">
    <img src="https://raw.githubusercontent.com/XiaoArnav/XiaoArnav/profile-stats/assets/stats-light.svg" width="100%" alt="Public merged pull requests and contributions to other owners' repositories.">
  </picture>
</a>

### Numerical and statistical computing

[pgQuant](https://github.com/pranshu05/pgQuant) is a PostgreSQL extension for quantitative computation, implemented in Rust.

My contributions address covariance estimation, numerical linear algebra, statistical inference, portfolio optimization, and the stability of financial computation.

| Area | Selected contributions |
| :--- | :--- |
| Covariance estimation | [Oracle Approximating Shrinkage](https://github.com/pranshu05/pgQuant/pull/154), evaluated across 7,200 Gaussian datasets, and [stable EWMA covariance](https://github.com/pranshu05/pgQuant/pull/101). |
| Numerical linear algebra | [Spectral covariance diagnostics](https://github.com/pranshu05/pgQuant/pull/157) and [nearest correlation matrix computation](https://github.com/pranshu05/pgQuant/pull/170) using modified alternating projections. |
| Streaming statistics | [Rolling covariance](https://github.com/pranshu05/pgQuant/pull/106) and [rolling volatility](https://github.com/pranshu05/pgQuant/pull/117) using mergeable centered statistical summaries. Rolling covariance achieved up to 54.38× speedup in the tested PostgreSQL workloads. |
| Hierarchical optimization | [Average-linkage clustering](https://github.com/pranshu05/pgQuant/pull/137) with up to 24.63× speedup and 73.87% lower peak process memory in standalone benchmarks. |
| Portfolio optimization | [Generalized risk budgeting](https://github.com/pranshu05/pgQuant/pull/175), [maximum diversification](https://github.com/pranshu05/pgQuant/pull/193), [solver termination handling](https://github.com/pranshu05/pgQuant/pull/197), and [constrained objective precision](https://github.com/pranshu05/pgQuant/pull/95). |
| Statistical regression | [Numerically stable OLS factor regression](https://github.com/pranshu05/pgQuant/pull/204) using binary scaling and QR decomposition. |
| Derivative computation | Numerical improvements to [Black–Scholes pricing](https://github.com/pranshu05/pgQuant/pull/223), [option sensitivities](https://github.com/pranshu05/pgQuant/pull/233), [implied volatility](https://github.com/pranshu05/pgQuant/pull/244), and [American option pricing](https://github.com/pranshu05/pgQuant/pull/258). |
| Software reliability | [Release verification](https://github.com/pranshu05/pgQuant/pull/141), [factor construction](https://github.com/pranshu05/pgQuant/pull/92), [portfolio sorting](https://github.com/pranshu05/pgQuant/pull/97), [return validation](https://github.com/pranshu05/pgQuant/pull/88), and [portfolio bucketing](https://github.com/pranshu05/pgQuant/pull/82). |

Numerical reference fixtures, benchmark methodology, regression tests, and reproducibility artifacts are documented in the corresponding pull requests where applicable.

Contributions initiated through KWoC 2026 and continued through SWoC 2027.

### Scientific software

[NoPayloadDB](https://github.com/BNLNPPS/nopayloaddb)

Submitted a [contribution](https://github.com/BNLNPPS/nopayloaddb/pull/148) addressing query parameter validation in scientific conditions data infrastructure, with Django and PostgreSQL regression verification.

### Projects

| Project | Description |
| :--- | :--- |
| [Avir](https://github.com/XiaoArnav/avir) | Atmospheric data analysis, geospatial visualization, and deterministic exposure modelling. |
| Shlita | Authorization and financial control infrastructure for autonomous AI agents. |

### Collaborative engineering

| Project | Contributions |
| :--- | :--- |
| [SocioTrack](https://github.com/stillzepta/sociotrack) | Intelligent systems, persistent agent memory, access control, and deployment reliability. |
| [NOËL](https://github.com/AbsoluteKarthik/noel-christmas-rush) | Game engine architecture, collision detection, procedural rendering, and responsive interfaces. |
| [ShipSafe](https://github.com/stillzepta/shipsafe) | Technical documentation and software architecture. |

## Research interests

Numerical analysis, computational statistics, numerical linear algebra, mathematical optimization, scientific machine learning, and reliable computational systems.

<sub>Public contribution statistics are generated using the GitHub Search API. Copilot-authored pull requests are excluded. External contributions are classified by repository ownership. Updated automatically through <a href=".github/workflows/refresh-stats.yml">GitHub Actions</a>.</sub>
