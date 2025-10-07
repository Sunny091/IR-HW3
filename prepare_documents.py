"""
準備文件用於建立索引
將 PubMed 資料集轉換為 Pyserini 所需的 JSONL 格式
"""
import json
import os
from collections import defaultdict


def parse_pubmed_data(input_file):
    """
    解析 PubMed 200k RCT 資料集
    格式：每篇文章包含多行，每行格式為 "sentence_label\tsentence_text"
    文章之間以空行分隔
    """
    documents = []
    current_doc = []
    doc_id = 0

    print(f"正在讀取 {input_file}...")

    with open(input_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()

            if line:  # 非空行
                # 分割標籤和文本
                parts = line.split('\t')
                if len(parts) >= 2:
                    sentence_text = parts[1]
                    current_doc.append(sentence_text)
            else:  # 空行，表示文章結束
                if current_doc:
                    # 合併所有句子成為一篇文章
                    full_text = ' '.join(current_doc)
                    documents.append({
                        'id': str(doc_id),
                        'contents': full_text
                    })
                    doc_id += 1
                    current_doc = []

        # 處理最後一篇文章（如果檔案不以空行結束）
        if current_doc:
            full_text = ' '.join(current_doc)
            documents.append({
                'id': str(doc_id),
                'contents': full_text
            })

    print(f"共解析 {len(documents)} 篇文章")
    return documents


def save_documents_to_jsonl(documents, output_dir):
    """
    將文件儲存為 JSONL 格式（每行一個 JSON 物件）
    """
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, 'documents.jsonl')

    print(f"正在儲存文件到 {output_file}...")

    with open(output_file, 'w', encoding='utf-8') as f:
        for doc in documents:
            json.dump(doc, f, ensure_ascii=False)
            f.write('\n')

    print(f"文件已儲存")
    return output_dir


def prepare_documents(input_file='pubmed_220_train.txt', output_dir='documents'):
    """
    準備文件用於建立索引
    """
    if not os.path.exists(input_file):
        print(f"錯誤：找不到輸入檔案 {input_file}")
        print("請先執行 download_data.py 下載資料集")
        return None

    documents = parse_pubmed_data(input_file)

    if documents:
        return save_documents_to_jsonl(documents, output_dir)

    return None


if __name__ == "__main__":
    prepare_documents()
