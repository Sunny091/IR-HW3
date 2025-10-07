"""
主程式：整合所有步驟
1. 下載資料集
2. 準備文件
3. 建立索引
4. 執行搜尋比較
"""
import os
import sys


def main():
    """
    執行完整的流程
    """
    print("="*70)
    print("PubMed 200k RCT 反向索引建立與搜尋比較")
    print("="*70)
    print()

    # 步驟 1: 下載資料集
    print("步驟 1: 下載資料集")
    print("-"*70)
    from download_data import download_pubmed_data
    data_file = download_pubmed_data()
    if not data_file or not os.path.exists(data_file):
        print("錯誤：資料集下載失敗")
        return
    print()

    # 步驟 2: 準備文件
    print("步驟 2: 準備文件（轉換為 JSONL 格式）")
    print("-"*70)
    from prepare_documents import prepare_documents
    documents_dir = prepare_documents()
    if not documents_dir:
        print("錯誤：文件準備失敗")
        return
    print()

    # 步驟 3: 建立索引
    print("步驟 3: 建立反向索引")
    print("-"*70)
    from build_index import build_index
    success = build_index()
    if not success:
        print("錯誤：索引建立失敗")
        return
    print()

    # 步驟 4: 執行搜尋比較
    print("步驟 4: 執行搜尋比較")
    print("-"*70)
    from search_comparison import compare_search_methods

    # 使用預設查詢 "cancer"
    compare_search_methods("cancer")

    print("\n" + "="*70)
    print("所有步驟完成！")
    print("="*70)
    print("\n提示：")
    print("- 可以執行 search_comparison.py 來測試更多查詢")
    print("- 索引儲存在 'indexes' 目錄")
    print("- 原始文件儲存在 'documents' 目錄")


if __name__ == "__main__":
    main()
