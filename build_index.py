"""
使用 Pyserini 建立反向索引
"""
import os
import subprocess
import sys


def build_index(input_dir='documents', index_dir='indexes'):
    """
    使用 Pyserini 建立反向索引
    """
    if not os.path.exists(input_dir):
        print(f"錯誤：找不到文件目錄 {input_dir}")
        print("請先執行 prepare_documents.py 準備文件")
        return False

    # 建立索引目錄
    os.makedirs(index_dir, exist_ok=True)

    print(f"正在建立索引...")
    print(f"輸入目錄：{input_dir}")
    print(f"索引目錄：{index_dir}")

    # 使用 Pyserini 的 Python API
    try:
        from pyserini.index import LuceneIndexReader

        # 建立索引的命令
        cmd = [
            'python3', '-m', 'pyserini.index.lucene',
            '--collection', 'JsonCollection',
            '--input', input_dir,
            '--index', index_dir,
            '--generator', 'DefaultLuceneDocumentGenerator',
            '--threads', '1',
            '--storePositions', '--storeDocvectors', '--storeRaw'
        ]

        print(f"執行命令：{' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print("索引建立成功！")

            # 顯示索引統計資訊
            try:
                index_reader = LuceneIndexReader(index_dir)
                stats = index_reader.stats()
                print(f"\n索引統計資訊：")
                print(f"文件數量：{stats['documents']:,}")
                print(f"非空文件數：{stats['non_empty_documents']:,}")
                print(f"總詞數：{stats['total_terms']:,}")
            except Exception as stats_error:
                print(f"\n索引建立成功，但無法讀取統計資訊：{stats_error}")
                print("這不影響索引的使用。")

            return True
        else:
            print(f"索引建立失敗")
            print(f"標準輸出：{result.stdout}")
            print(f"錯誤訊息：{result.stderr}")
            return False

    except Exception as e:
        print(f"建立索引時發生錯誤：{e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    build_index()
