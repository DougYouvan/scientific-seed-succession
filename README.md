# Scientific Seed Succession

Can a successor use a scientific notebook to reconstruct an experiment and make a new prediction after the original investigator’s program is gone?

Douglas C. Youvan and ChatGPT, December 6, 2026. This deposit contains two small experiments on one computer. The instrument measures the time required to search for an absent integer in collections of different sizes. All reported timings are real measurements. Both experiments commit predictions before measuring the reserved sizes.

**[Download the complete experiments, notebooks and raw records](Scientific_Seed_Succession.zip)**

## Two ways to inherit an experiment

1. **Executable handoff.** After a three-second timer, the first investigator measured a case with nearly constant lookup time. It passed its program and notebook to a fresh process, then exited. The successor used that procedure on a different collection and found approximately proportional growth.
2. **Notebook-only handoff.** A fresh AI investigator received the first investigator’s original notebook, a measurement interface, and a new case. It wrote a new program, compared candidate models using 80 training measurements, and selected square-root growth. The operator collected the two held-out measurements after the investigator had exited.

| Notebook-only trial | Predicted time per lookup | Observed median | Absolute error |
| ---: | ---: | ---: | ---: |
| 65,536 items | 1,102.76 ns | 1,073.35 ns | 2.74% |
| 262,144 items | 2,172.40 ns | 2,154.36 ns | 0.84% |

The undisclosed implementation put the integers into about √n buckets and searched one bucket. The founder’s notebook contained a single nearly flat result. The new investigator used its prior training to design its analysis. The notebook’s independent contribution is unknown because the study had no no-notebook control. Both forecasts test the same mechanism. A software timer on a powered host supplied the wake-up signal.

## Inside the archive

| Path | Contents |
| --- | --- |
| `executable-handoff/` | Original two-generation program, protocol and measurements |
| `notebook-handoff/history.json` | The original notebook received by the fresh investigator |
| `notebook-handoff/investigator.py` | The new program written from the notebook and laboratory interface |
| `notebook-handoff/recorded/` | Timestamped prospective predictions, all measurements and scores |
| `verify.py` | Integrity and scoring checks for the preserved experiment |

Archive SHA-256: `64ed62a4fae782abfb3ea1c842a3e10f75f7a20e17cac790778fad1db5b1d75a`

## Reproduce

Use Python 3.10 or newer and its standard library. Extract the archive, then run these commands from its top-level directory:

```sh
python verify.py
python executable-handoff/run.py > new-executable-run.json
python notebook-handoff/run_trial.py new-notebook-run
```

The first command checks the preserved evidence without taking new measurements. The next two produce fresh timings on your computer. Give the notebook trial a new output directory each time. Rerunning the frozen investigator reproduces the measurement procedure. Repeating the original blind handoff also requires a fresh investigator who has received only the founder’s notebook and the measurement interface, before seeing the answer or either program.
