import json
import re
import torch
import pandas as pd
import gradio as gr
from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor, BitsAndBytesConfig
from qwen_vl_utils import process_vision_info

MODEL_ID = "Qwen/Qwen2.5-VL-7B-Instruct"

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.float16,
)

processor = AutoProcessor.from_pretrained(
    MODEL_ID, min_pixels=256 * 28 * 28, max_pixels=1024 * 28 * 28
)
model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
    MODEL_ID,
    device_map="auto",
    torch_dtype=torch.float16,
    quantization_config=bnb_config,
)
model.eval()

PROMPT = """Extract invoice fields from the image into valid JSON ONLY (no markdown, no explanation) with this exact schema:
{
  "invoice_number": null,
  "invoice_date": null,
  "seller_name": null,
  "buyer_name": null,
  "line_items": [{"product_name": null, "quantity": null, "unit_price": null}],
  "tax": null,
  "total_amount": null
}
Keep original Arabic/English text and numbers as printed without translation."""

def extract_invoice(image):
    if image is None:
        return {"error": "ارفع صورة فاتورة أولاً"}, pd.DataFrame(), None, None

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "image", "image": image},
                {"type": "text", "text": PROMPT},
            ],
        }
    ]

    text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    image_inputs, video_inputs = process_vision_info(messages)
    inputs = processor(
        text=[text], images=image_inputs, videos=video_inputs, padding=True, return_tensors="pt"
    ).to(model.device)

    with torch.no_grad():
        generated_ids = model.generate(**inputs, max_new_tokens=1024, do_sample=False)

    generated_ids_trimmed = [
        out_ids[len(in_ids):] for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
    ]
    raw_output = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True)[0]

    match = re.search(r"\{.*\}", raw_output, re.DOTALL)
    try:
        data = json.loads(match.group(0)) if match else {"raw_output": raw_output}
    except Exception:
        data = {"error": "فشل تحليل JSON", "raw_output": raw_output}

    json_path = "extracted_invoice.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    items_df = pd.DataFrame(data.get("line_items", []))
    summary_df = pd.DataFrame([{k: v for k, v in data.items() if k != "line_items"}])
    excel_path = "extracted_invoice.xlsx"
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        summary_df.to_excel(writer, sheet_name="Summary", index=False)
        items_df.to_excel(writer, sheet_name="Line_Items", index=False)

    return data, items_df, json_path, excel_path

with gr.Blocks(title="AI Invoice Parser", theme=gr.themes.Default(primary_hue="blue")) as demo:
    gr.Markdown("# 🧾 نظام استخراج بيانات الفواتير (AI Invoice Parser)")
    gr.Markdown("ارفع صورة الفاتورة (عربي أو إنجليزي) لاستخراج البيانات تلقائياً بصيغة JSON وExcel.")

    with gr.Row():
        with gr.Column(scale=1):
            img_input = gr.Image(type="pil", label="صورة الفاتورة")
            run_btn = gr.Button("استخراج البيانات", variant="primary")

        with gr.Column(scale=1):
            json_out = gr.JSON(label="البيانات المستخرجة (JSON)")
            table_out = gr.Dataframe(label="جدول الأصناف (Line Items)")
            with gr.Row():
                json_file = gr.File(label="تحميل JSON")
                excel_file = gr.File(label="تحميل Excel")

    run_btn.click(
        fn=extract_invoice,
        inputs=[img_input],
        outputs=[json_out, table_out, json_file, excel_file],
    )

if __name__ == "__main__":
    demo.launch(share=True)
