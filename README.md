# Reassessing the Cost of Offset Invariance in Robot Force–Torque Classification

This repository preserves the original seven experiment blocks for the study of offset invariance in robot force–torque signals. The analysis separates a controlled mean–shape comparison, the choice of invariant representation, and an exploratory comparison on short Hannover contact snippets.

## Check the archived scores

Download or clone this repository and run the following command from its root with Python 3. The verification uses only the standard library.

```sh
python3 verify_original.py
```

The script verifies the [experiment archive](original_experiments.zip) against [its SHA-256 digest](original.sha256), checks all seven prediction ledgers and reconstructs [clean balanced accuracy](clean_scores.csv). It pools held-out folds by repeat, averages class recall, then averages repeats and tasks equally. The 667,512 rows include repeated predictions and artificial perturbations. They do not count independent acquisitions.

## Refit the models

Extract `original_experiments.zip` into an empty directory and follow `REPRODUCE.md` inside. It includes the experiment code, configurations, archived predictions, splits and supporting records. The matched Fourier comparison has its own environment. Full Hannover refitting needs a separate download from the data provider. Keep new results outside the archive.

## Interpreting the results

At fifteen samples on REF, raw, centered and S4 features attain 55.9%, 52.4% and 62.0% clean balanced accuracy in their respective historical RBF pipelines. The fixed-metric experiment separately tests the contribution of channel means. The Hannover comparison reuses selected snippets with different time spans and sensing conditions. It provides an exploratory comparison under matched algorithmic conventions.

## Sources and licensing

- Luis Lopes and Luis Camarinha-Matos, [Robot Execution Failures](https://doi.org/10.24432/C5M89N), UCI Machine Learning Repository (1998), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The five LP files are unchanged. Grouping, feature extraction and prediction tables are derived analyses.
- Aran Mohammad, [Datasets for classification and regression in human-robot interaction with parallel robots](https://doi.org/10.25835/6khpt790) (2025), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The Hannover outcomes and source indices are derived from selected nonoverlapping contact windows and retain that licence. The original body archive is available separately from the provider.
