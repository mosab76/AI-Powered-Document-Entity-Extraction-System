# Member 3 - AI Models (NER and Vision Language Models)

## Folders
- NER/: BIO-tagged dataset (ner_train/validation/test.jsonl), trained model, predictions (JSON), reports
- VLM/: raw JSON outputs and inference times for Qwen, Gemma and Llama
- unified_prompt.txt: the prompt sent to all three models
- notebook (.ipynb): implementation code

## NER
- Labels: INVOICE_NUMBER, INVOICE_DATE, SELLER_NAME, BUYER_NAME, PRODUCT_NAME, QUANTITY, UNIT_PRICE, TAX, TOTAL_AMOUNT
- Training data built from canonical + text_md; word tokenization with first-subword label alignment
- Model: xlm-roberta-base, 3 epochs, learning rate 3e-5, batch size 8, max length 512, stride 64
- Clean text test set: micro F1 = 0.9997
- OCR text (40 invoices): micro F1 = 0.117 (EasyOCR), 0.156 (Tesseract)

## VLM comparison on the same 20 invoices
```
                                   model  invoices  mean_sec  median_sec  min_sec  max_sec valid_json
             Qwen/Qwen2.5-VL-7B-Instruct        20     41.11       41.68    22.59    57.71      20/20
                    google/gemma-3-4b-it        20     45.46       41.38    19.37   163.68      19/20
meta-llama/Llama-3.2-11B-Vision-Instruct        20     99.04       61.30    32.59   266.97      13/20
```

## All runs
```
                                   model  invoices  mean_sec  median_sec  min_sec  max_sec valid_json
             Qwen/Qwen2.5-VL-7B-Instruct        40     39.38       39.12    18.72    60.77      40/40
                    google/gemma-3-4b-it        40     47.33       39.28    19.37   166.95      37/40
meta-llama/Llama-3.2-11B-Vision-Instruct        20     99.04       61.30    32.59   266.97      13/20
```

## Testing conditions
Same prompt, 4-bit quantization, image longest side 1024, max 1536 new tokens, no sampling.

## Limitations
- The dataset is synthetic, so the clean-text NER score does not reflect real invoices.
- NER was trained on clean text only; performance drops sharply on OCR text.
- Only one NER model (xlm-roberta-base) was trained.
- Qwen had an additional max_pixels limit, so image conditions were not fully identical.
- Llama was run on 20 invoices only because of time limits.
- valid_json measures output format only, not whether the extracted values are correct.


## VLM Accuracy (same 20 invoices, same rules for all models)

Exact-match against the canonical ground truth. Arabic/English digits and separators normalized equally.
"Lenient" additionally accepts names with >= 85% similarity (most errors were a single letter).

| Model | Strict mean | Lenient mean |
|---|---|---|
| Qwen2.5-VL-7B | 56.3% | 66.2% |
| Gemma-3-4b | 32.4% | 38.8% |
| Llama-3.2-11B-Vision | 11.8% | 12.6% |

Notes:
- Qwen got total_amount right on 95% of the 20 invoices.
- Only 20 invoices, so results are indicative, not final.
- Llama: 7 of 20 outputs were not valid JSON, which lowers its score.
- Qwen ran with a reduced image size limit (max_pixels); sharper images may help.
- Files: vlm_accuracy_same20_strict.csv, vlm_accuracy_same20_lenient.csv, vlm_accuracy_per_invoice.csv, vlm_accuracy_chart.png
