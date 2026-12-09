# Khaled Waleed - Evaluation Inputs and Outputs

## Folders
- `inputs/`: the accuracy and comparison files used for the evaluation (VLM accuracy per entity on 40 invoices and on the same 20 invoices, strict and lenient, per-invoice accuracy, run speed and JSON validity, accuracy chart)
- `outputs/`: the evaluation outputs (summary CSVs, comparison charts, `model_comparison_report.md`)

## Notebook
Evaluation notebook (Colab): https://colab.research.google.com/drive/1fnRrCFxGK9GkTg9IQwiGKvErgxKJvZH4

The notebook lives in Drive as a Colab shortcut and is linked here instead of being committed as a file.

## Files

### inputs
- `comparison_all_runs.csv`: inference time and valid-JSON count per model, all runs
- `comparison_same_invoices.csv`: same, restricted to the 20 invoices all three models ran
- `vlm_accuracy_40.csv`, `vlm_accuracy_40_strict.csv`, `vlm_accuracy_40_lenient.csv`: per-entity accuracy on the 40 invoices, strict and lenient rules
- `vlm_accuracy_same20.csv`: per-entity accuracy on the same 20 invoices
- `vlm_accuracy_per_invoice.csv`: per-invoice accuracy for each model
- `vlm_accuracy_chart.png`: accuracy chart

### outputs
- `summary_accuracy_40.csv`, `summary_accuracy_same20.csv`: accuracy summary per model
- `summary_by_prefix.csv`: accuracy by invoice prefix (AE, EG, GENERIC, IR, SA)
- `summary_per_invoice_entities.csv`: per-invoice accuracy per entity
- `summary_runs_and_speed.csv`: runs, speed and JSON validity per model
- `summary_strict_vs_lenient.csv`: strict vs lenient accuracy gap
- `member4_comparison_chart.png`, `member4_per_entity_chart.png`: comparison charts
- `model_comparison_report.md`: written comparison report

## Notes
- The three accuracy files for the 40-invoice set (`vlm_accuracy_40.csv`, `_strict`, `_lenient`) differ only in the scoring rule: `vlm_accuracy_40.csv` and `_strict` hold the exact-match numbers, `_lenient` accepts names with 85% or more similarity.
- Llama-3.2-11B-Vision was run on the 20-invoice subset only, so it has no row in the 40-invoice files.
