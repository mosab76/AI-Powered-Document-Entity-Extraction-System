# Member 4 – Model Evaluation & Comparison Report

## 1. Executive Summary & Recommended Model
- **Recommended Model for Fine-Tuning:** **Qwen/Qwen2.5-VL-7B-Instruct**
- **Reason:** Achieves the highest overall entity extraction accuracy across all evaluated sets (`54.1` mean on 40 invoices vs. `33.3` for Gemma-3-4B; `55.7` on same 20 invoices vs. `32.9` for Gemma-3-4B and `11.8` for Llama-3.2-11B), maintains `40/40` valid JSON outputs, and has the fastest mean inference time (`39.38s`).

## 2. Inference Speed & JSON Validity (`comparison_all_runs.csv`)
| model                                    |   invoices |   mean_sec |   median_sec |   min_sec |   max_sec | valid_json   |
|:-----------------------------------------|-----------:|-----------:|-------------:|----------:|----------:|:-------------|
| Qwen/Qwen2.5-VL-7B-Instruct              |         40 |      39.38 |        39.12 |     18.72 |     60.77 | 40/40        |
| google/gemma-3-4b-it                     |         40 |      47.33 |        39.28 |     19.37 |    166.95 | 37/40        |
| meta-llama/Llama-3.2-11B-Vision-Instruct |         20 |      99.04 |        61.3  |     32.59 |    266.97 | 13/20        |

## 3. Entity Accuracy Summary (40 Invoices – `vlm_accuracy_40.csv`)
| model   |   invoice_number |   invoice_date |   seller_name |   buyer_name |   tax |   total_amount |   product_name |   quantity |   unit_price |   mean |
|:--------|-----------------:|---------------:|--------------:|-------------:|------:|---------------:|---------------:|-----------:|-------------:|-------:|
| gemma   |             42.5 |             45 |          22.5 |         17.5 |  27.5 |           47.5 |           41.6 |       35.7 |         20.1 |   33.3 |
| qwen    |             67.5 |             75 |          52.5 |         27.5 |  42.5 |           90   |           55.6 |       45.1 |         30.8 |   54.1 |

## 4. Entity Accuracy Summary (Same 20 Invoices – `vlm_accuracy_same20.csv`)
| model   |   invoice_number |   invoice_date |   seller_name |   buyer_name |   tax |   total_amount |   product_name |   quantity |   unit_price |   mean |
|:--------|-----------------:|---------------:|--------------:|-------------:|------:|---------------:|---------------:|-----------:|-------------:|-------:|
| gemma   |               40 |             50 |            15 |           20 |    30 |             50 |           40.5 |       30.7 |         20.3 |   32.9 |
| llama   |               15 |             35 |             5 |            5 |     5 |             30 |            6.2 |        0   |          5   |   11.8 |
| qwen    |               75 |             70 |            55 |           30 |    50 |             95 |           55.1 |       42.6 |         28.9 |   55.7 |

## 5. Per-Invoice Entity Breakdown (`summary_per_invoice_entities.csv`)
|    | model   |   mean |   entity_f1_proxy |   invoice_number |   invoice_date |   seller_name |   buyer_name |   tax |   total_amount |   product_name |   quantity |   unit_price |
|---:|:--------|-------:|------------------:|-----------------:|---------------:|--------------:|-------------:|------:|---------------:|---------------:|-----------:|-------------:|
|  0 | gemma   |   0.33 |              0.33 |             0.42 |           0.45 |          0.22 |         0.18 |  0.28 |           0.48 |           0.42 |       0.36 |         0.2  |
|  1 | llama   |   0.12 |              0.12 |             0.15 |           0.35 |          0.05 |         0.05 |  0.05 |           0.3  |           0.06 |       0    |         0.05 |
|  2 | qwen    |   0.54 |              0.54 |             0.68 |           0.75 |          0.52 |         0.28 |  0.42 |           0.9  |           0.56 |       0.45 |         0.31 |

## 6. Regional / Prefix Breakdown (`summary_by_prefix.csv`)
|    | model   |   AE |   EG |   GENERIC |   IR |   SA |
|---:|:--------|-----:|-----:|----------:|-----:|-----:|
|  0 | gemma   | 0.32 | 0.28 |      0.88 | 0.06 | 0.18 |
|  1 | llama   | 0.19 | 0.19 |      0.19 | 0    | 0.07 |
|  2 | qwen    | 0.55 | 0.49 |      0.93 | 0.38 | 0.38 |

## 7. Per-Entity Chart & Key Observations (`member4_per_entity_chart.png`)
- Chart saved at: `outputs/member4_per_entity_chart.png`
- **Strongest Qwen fields:** `total_amount` (90.0 vs. 47.5 for Gemma), `invoice_date` (75.0 vs. 45.0), `invoice_number` (67.5 vs. 42.5), and `seller_name` (52.5 vs. 22.5).
- **Hardest fields overall:** `buyer_name`, `unit_price`, and `tax`—prime candidates for targeted examples during Member 5 fine-tuning.

## 8. Strict vs. Lenient Evaluation Comparison
|                 |   strict |   diff_lenient_minus_strict |
|:----------------|---------:|----------------------------:|
| ('40', 'gemma') |     33.3 |                       -33.3 |
| ('40', 'qwen')  |     54.1 |                       -54.1 |

## 8. Fixed Strict vs. Lenient Comparison
|   subset | model   |   lenient |   strict |   diff_lenient_minus_strict |
|---------:|:--------|----------:|---------:|----------------------------:|
|       40 | gemma   |      38.1 |     33.3 |                         4.8 |
|       40 | qwen    |      64.3 |     54.1 |                        10.2 |
