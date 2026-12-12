import os
import csv
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=os.getenv("ARK_API_KEY")
)
model_id = os.getenv("ARK_EP_ID")

def generate_listing(product_name, material, max_retry=2):
    prompt = f"""
你是沃尔玛美国站跨境Listing文案专员。
产品名称：{product_name}，材质：{material}
输出严格用 --- 分割成三段：
第一段：英文标题，适合沃尔玛搜索，不要堆砌，禁止 perfect、best、top 这类词，不带商标。
第二段：5条英文短卖点，每条以 - 开头，简洁，适合跨境。
第三段：风险词检查，有风险就列出，没有就写 none。
不要额外解释、不要中文。
"""
    for attempt in range(max_retry):
        try:
            resp = client.chat.completions.create(
                model=model_id,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            content = resp.choices[0].message.content.strip()
            parts = content.split("---")
            title = parts[0].strip() if len(parts) >= 1 else ""
            bullets = parts[1].strip() if len(parts) >= 2 else ""
            risk = parts[2].strip() if len(parts) >= 3 else "none"
            return title, bullets, risk
        except Exception as e:
            print(f"调用失败，重试 {attempt+1}：{e}")
            time.sleep(1.2)
    return "", "", "fail"

def main():
    input_path = r"D:\vscode\walmart_ai_tool\input.csv"
    output_path = r"D:\vscode\walmart_ai_tool\output_result.csv"

    rows_out = []
    with open(input_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            p_name = row.get("product_name", "")
            p_mat = row.get("material", "")
            print(f"正在处理：{p_name}")
            t, b, r = generate_listing(p_name, p_mat)
            rows_out.append({
                "product_title": t,
                "bullets": b,
                "risk_check": r
            })
            time.sleep(0.8)

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["product_title", "bullets", "risk_check"])
        writer.writeheader()
        writer.writerows(rows_out)
    print("✅ 全部完成，输出 output_result.csv")

if __name__ == "__main__":
    main()
