"""
比較暴力搜尋法和反向索引搜尋的時間差異
"""
import json
import time
import os
from pyserini.search.lucene import LuceneSearcher


def load_documents(documents_dir='documents'):
    """
    載入所有文件用於暴力搜尋
    """
    documents = []
    jsonl_file = os.path.join(documents_dir, 'documents.jsonl')

    if not os.path.exists(jsonl_file):
        print(f"錯誤：找不到文件檔案 {jsonl_file}")
        return None

    print(f"正在載入文件...")
    with open(jsonl_file, 'r', encoding='utf-8') as f:
        for line in f:
            doc = json.loads(line)
            documents.append(doc)

    print(f"載入 {len(documents)} 篇文件")
    return documents


def linear_scan_search(query, documents):
    """
    暴力搜尋法（線性掃描）
    遍歷所有文件，檢查是否包含查詢詞
    """
    results = []
    query_lower = query.lower()

    for doc in documents:
        # 檢查文件內容是否包含查詢詞（不區分大小寫）
        if query_lower in doc['contents'].lower():
            results.append({
                'id': doc['id'],
                'contents': doc['contents']
            })

    return results


def inverted_index_search(query, searcher, k=100000):
    """
    使用反向索引搜尋
    k: 返回的最大結果數（設大一點以確保獲取所有相關文件）
    """
    hits = searcher.search(query, k=k)
    results = []

    for hit in hits:
        doc = searcher.doc(hit.docid)
        results.append({
            'id': hit.docid,
            'contents': doc.raw(),
            'score': hit.score
        })

    return results


def compare_search_methods(query, documents_dir='documents', index_dir='indexes'):
    """
    比較兩種搜尋方法的效能
    """
    print(f"\n{'='*60}")
    print(f"查詢：'{query}'")
    print(f"{'='*60}\n")

    # 載入文件（只載入一次，不計入搜尋時間）
    documents = load_documents(documents_dir)
    if not documents:
        return

    # 初始化 Pyserini searcher（只初始化一次，不計入搜尋時間）
    if not os.path.exists(index_dir):
        print(f"錯誤：找不到索引目錄 {index_dir}")
        print("請先執行 build_index.py 建立索引")
        return

    print(f"初始化搜尋引擎...")
    searcher = LuceneSearcher(index_dir)
    print()

    # 1. 暴力搜尋法（線性掃描）
    print("1. 暴力搜尋法（Linear Scan）")
    print("-" * 60)
    start_time = time.time()
    linear_results = linear_scan_search(query, documents)
    linear_time = time.time() - start_time
    print(f"找到 {len(linear_results):,} 篇相關文件")
    print(f"搜尋時間：{linear_time:.6f} 秒")

    # 顯示前 3 筆結果
    print("\n前 3 筆結果：")
    for i, doc in enumerate(linear_results[:3]):
        preview = doc['contents'][:150] + \
            '...' if len(doc['contents']) > 150 else doc['contents']
        print(f"\n[{i+1}] ID: {doc['id']}")
        print(f"內容預覽: {preview}")

    # 2. 反向索引搜尋
    print(f"\n{'='*60}")
    print("2. 反向索引搜尋（Inverted Index）")
    print("-" * 60)
    start_time = time.time()
    index_results = inverted_index_search(query, searcher)
    index_time = time.time() - start_time
    print(f"找到 {len(index_results):,} 篇相關文件（按相關性排序）")
    print(f"搜尋時間：{index_time:.6f} 秒")

    # 顯示前 3 筆結果
    print("\n前 3 筆結果（按相關性排序）：")
    for i, doc in enumerate(index_results[:3]):
        doc_content = json.loads(doc['contents'])['contents']
        preview = doc_content[:150] + \
            '...' if len(doc_content) > 150 else doc_content
        print(f"\n[{i+1}] ID: {doc['id']}")
        print(f"相關性分數: {doc['score']:.4f}")
        print(f"內容預覽: {preview}")

    # 3. 效能比較
    print(f"\n{'='*60}")
    print("效能比較")
    print("-" * 60)
    print(f"暴力搜尋時間：{linear_time:.6f} 秒")
    print(f"反向索引時間：{index_time:.6f} 秒")

    if index_time > 0:
        speedup = linear_time / index_time
        time_saved = (1 - index_time / linear_time) * 100

        if speedup > 1:
            print(f"速度提升：{speedup:.2f} 倍")
            print(f"時間節省：{time_saved:.2f}%")
        else:
            print(f"⚠️  注意：在這個查詢中，反向索引稍慢（{1/speedup:.2f} 倍）")
            print(f"   這可能是因為查詢詞過於常見，或結果集太大")
            print(f"   但反向索引提供了相關性排序，這是暴力搜尋做不到的！")

    print(f"{'='*60}\n")

    # 4. 額外說明
    print("📊 搜尋結果分析：")
    print("-" * 60)
    print(f"• 暴力搜尋：找到所有包含 '{query}' 的文件（簡單字串匹配）")
    print(f"• 反向索引：找到最相關的文件並按相關性排序（考慮詞頻、文件長度等）")
    print(f"• 結果數量可能不同是因為反向索引使用了更複雜的匹配算法")
    print()


def main():
    """
    主程式
    """
    # 測試多個查詢
    test_queries = [
        "cancer",
        "diabetes",
        "treatment",
        "patients with heart disease"  # 測試多詞查詢
    ]

    for query in test_queries:
        compare_search_methods(query)
        print("\n")


if __name__ == "__main__":
    main()
