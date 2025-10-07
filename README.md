# PubMed 200k RCT 反向索引建立與搜尋比較

## 專案說明

本專案使用 Pyserini 工具建立 PubMed 200k RCT 資料集的反向索引，並比較**暴力搜尋法（線性掃描）**與**反向索引搜尋**的效能差異。

## 資料集

-   **名稱**: PubMed 200k RCT dataset
-   **來源**: https://www.dropbox.com/s/miyb2awm2esrcpk/pubmed%20220%20train.txt?dl=0
-   **描述**: 醫學摘要的序列句子分類資料集
-   **參考文獻**: Franck Dernoncourt, Ji Young Lee. PubMed 200k RCT: a Dataset for Sequential Sentence Classification in Medical Abstracts. IJCNLP 2017.

## 環境需求

-   Python 3.8+
-   Java 11+ (Pyserini 需要)

## 快速開始

### 1. 建立虛擬環境並安裝套件

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. 執行程式

#### 方法 A: 執行完整流程（推薦首次使用）

```bash
python main.py
```

這會自動執行：

1. 下載資料集
2. 準備文件（轉換為 JSONL 格式）
3. 建立反向索引
4. 執行搜尋比較

⏱️ **預計時間**: 10-15 分鐘（首次執行）

#### 方法 B: 分步執行

```bash
# 步驟 1: 下載資料集
python download_data.py

# 步驟 2: 準備文件
python prepare_documents.py

# 步驟 3: 建立索引
python build_index.py

# 步驟 4: 搜尋比較
python search_comparison.py
```

## 檔案結構

```
HW3/
├── README.md                  # 本檔案
├── 實驗結果總結.md             # 實驗結果與分析
├── requirements.txt           # Python 相依套件
├── main.py                    # 主程式（整合所有步驟）
├── download_data.py           # 下載資料集
├── prepare_documents.py       # 準備文件
├── build_index.py             # 建立索引
├── search_comparison.py       # 搜尋比較
├── pubmed_220_train.txt       # 下載的資料集（自動生成）
├── documents/                 # 準備好的文件（自動生成）
└── indexes/                   # 反向索引（自動生成）
```

## 搜尋方法比較

### 1. 暴力搜尋法（Linear Scan）

-   **原理**: 遍歷所有文件，檢查是否包含查詢詞
-   **時間複雜度**: O(n)
-   **優點**: 實作簡單，無需預處理
-   **缺點**: 速度慢，無法排序

### 2. 反向索引搜尋（Inverted Index）

-   **原理**: 使用 Pyserini/Lucene 建立的索引快速查找
-   **時間複雜度**: O(log n) ~ O(1)
-   **優點**: 搜尋快速，提供相關性排序
-   **缺點**: 需要預先建立索引，佔用額外空間

## 輸出範例

```
============================================================
查詢：'glioblastoma'
============================================================

1. 暴力搜尋法（Linear Scan）
------------------------------------------------------------
找到 106 篇相關文件
搜尋時間：0.270020 秒

2. 反向索引搜尋（Inverted Index）
------------------------------------------------------------
找到 106 篇相關文件（按相關性排序）
搜尋時間：0.078170 秒

效能比較
------------------------------------------------------------
暴力搜尋時間：0.270020 秒
反向索引時間：0.078170 秒
速度提升：3.45 倍
時間節省：71.05%
```

## 重要發現

詳細的實驗分析請參考 **[實驗結果總結.md](實驗結果總結.md)**

### 關鍵結論

1. **罕見詞查詢**（如 "glioblastoma"）

    - 反向索引明顯更快（約 3-5 倍）
    - 適合專業術語搜尋

2. **常見詞查詢**（如 "cancer"）

    - 暴力搜尋可能較快（結果集大時）
    - 反向索引提供相關性排序的優勢

3. **反向索引的價值**
    - 不只是速度，更重要的是相關性排序
    - 支援複雜查詢（布林、片語等）
    - 大規模資料集時優勢更明顯

## 資料統計

-   **文件數量**: 190,654 篇
-   **總詞數**: 36,927,114 個
-   **原始資料大小**: ~200 MB
-   **索引大小**: ~500 MB

## 注意事項

1. 首次執行會下載約 200MB 的資料集
2. 建立索引需要 5-10 分鐘
3. 確保有足夠的磁碟空間（約 1GB）
4. 如看到 `WARNING: Using incubator modules: jdk.incubator.vector` 是正常的，不影響功能

## 參考資源

-   **Pyserini**: https://github.com/castorini/pyserini
-   **Pyserini 文件**: https://github.com/castorini/pyserini#how-do-i-index-and-search-my-own-documents
