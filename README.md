# Market & Welfare Studio

**A complete offline economics application: desktop GUI, command line, batch reports.**

Demand elasticity, market concentration, welfare, trade gravity and input-output analysis.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com> — MIT License.

## Why this is a full application

- **6 to 9 analytical engines in one program**, not separate scripts.
- **Desktop GUI**: choose a module, paste or load JSON, run, and save a styled HTML report.
- **Command line**: `list`, `run`, `batch`, `report` and `gui` subcommands.
- **Batch processing**: point it at a folder of JSON files and get per-file JSON plus HTML reports.
- **Self-contained reports**: inline CSS and SVG charts, no web server or external assets.
- **Offline and auditable**: every calculation lives in `src/market_welfare_studio/engines.py`.

## Modules

- `elasticity_lab` — Estimate demand elasticity, classify responsiveness and suggest pricing moves.
- `market_structure` — Concentration ratios, HHI and competition screening.
- `welfare_economics` — Equilibrium, surplus and deadweight loss from a tax or price floor.
- `trade_gravity` — Estimate distance and income elasticities in a gravity model of trade.
- `input_output` — Leontief inverse and output multipliers for a two-sector economy.

## Install and run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
market-welfare-studio gui
market-welfare-studio list
market-welfare-studio run elasticity_lab examples/elasticity_lab.json --report report.html
```

Windows standalone executable:

```powershell
.\dist\market-welfare-studio.exe
.\dist\market-welfare-studio.exe list
.\dist\market-welfare-studio.exe run elasticity_lab examples/elasticity_lab.json --json
```

Double-clicking the `.exe` opens the desktop application.

## Use case 1 — Analyst briefing
Open the GUI, load `examples/elasticity_lab.json`, pick the module, press **Run analysis**,
then **Save HTML report**. The report contains the numbers, an SVG chart and a
plain-language `AI analyst` interpretation suitable for a memo.

## Use case 2 — Scheduled batch reporting
Place files named `case.elasticity_lab.json` in a folder and run
`market-welfare-studio batch folder --outdir folder/reports`. Each input produces a result JSON
and an HTML report, so a weekly economic monitor can be automated with Task Scheduler.

## Use case 3 — Teaching and audit
Each engine is a short deterministic function with no hidden state. Change one input
value, rerun, and compare the report. Students and reviewers can trace every figure
back to the source formula, while the narrative line explains the economic meaning.

## Use case 4 — Research pipeline
Use `--json` on the CLI to emit structured results into a notebook or spreadsheet
builder. Combine several modules on the same dataset to cross-check an inference,
a forecast and a risk measure before writing conclusions.

## Files

- `src/market_welfare_studio/engines.py` — all analytical engines and insight generators
- `src/market_welfare_studio/analysis.py` — orchestration, batch processing, HTML/SVG reporting
- `src/market_welfare_studio/cli.py` — command line interface
- `src/market_welfare_studio/gui.py` — Tkinter desktop application
- `examples/*.json` — one runnable sample per module
- `docs/hero.png`, `docs/demo.mp4` — locally generated media
- `dist/market-welfare-studio.exe` — standalone Windows executable

## Licence

MIT. Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>.
