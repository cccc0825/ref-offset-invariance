# REF sensitivity analyses

Companion to *Reassessing the Cost of Offset Invariance in Robot Force–Torque Classification*. These two post hoc checks use existing Robot Execution Failures (REF) recordings. They require no Hannover data or remote downloads once dependencies are installed.

## Run

Use Python 3.12 in a clean environment. From the repository root run

```sh
python -m pip install -r requirements-sensitivity.txt
python -B verify_sensitivity.py
```

The verifier checks SHA-256 hashes and runs in a temporary directory. It compares four generated CSV files byte for byte with the archived results and checks the summary metrics and counts. To retain new outputs, extract [ref_sensitivity.zip](ref_sensitivity.zip), enter the extracted `ref_sensitivity` directory, and run the following commands. File paths below refer to the extracted directory.

```sh
mkdir replay
python -B paired.py replay
python -B scale.py replay
```

## Paired input reweighting

Across 463 records, each of 251 distinct complete input arrays receives a shared exponential weight within each of 10,000 draws (seed 8338). Duplicate records and conflicting labels are retained. Class recalls are averaged within each task, giving equal weight to the three repeats and five tasks. The same weights apply across methods, prefixes and tasks. With fixed out-of-fold predictions, the task-average S4 minus raw balanced accuracy difference was +0.68 percentage points at five samples (central 95% range −3.42 to +4.44) and +6.09 at fifteen (+2.35 to +9.97). Only LP4 individually excluded zero at fifteen samples. These pointwise ranges measure sensitivity to observed input composition. They omit variation from retraining, new splits and new acquisitions.

See `reference/paired_ranges.csv` for all seven contrasts and `reference/groups_by_fold.csv` for class and fold counts. The original paired analysis used NumPy 2.3.5. The common replay environment is pinned in `requirements.txt`.

## Artificial offset scale

The five-sample raw RBF SVM uses training-prefix feature standardization throughout. The 45 fits reuse saved splits and selected C values. For each trajectory and perturbation seed we keep the random direction fixed and vary the training rows used to estimate the scale of the artificial shift at amplitude one. Full-window scaling gives 28.90% balanced accuracy and prefix scaling gives 26.78%. The clean score is 51.91%. All 5,556 original clean and full-scale predictions matched. The 9,723 rows in `reference/paired_predictions.csv` include the additional prefix-scale predictions. Scores in `metrics.csv` and `scale_summary.json` are proportions. The latter also records the original runtime and archived linear SVM checks.

## Provenance

Luis Lopes and Luis Camarinha-Matos (1998), [Robot Execution Failures](https://doi.org/10.24432/C5M89N), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The five LP data files are unmodified. Derived files include grouped splits, fitted hyperparameters, predictions, and scores. All injected offsets are artificial.

The five compressed prediction extracts preserve all clean five- and fifteen-sample rows, plus the original five-sample raw RBF amplitude-one rows. The source run names, original prediction-file digests and extract row counts are in `reference/sources.json`. The original splits and fits are included. The scripts use local extracts and a separate output directory. The two plan files document the internal analysis choices and timing, with editorial wording adapted for release. No model selection is repeated.
