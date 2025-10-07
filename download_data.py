"""
下載 PubMed 200k RCT 資料集
"""
import requests
import os


def download_pubmed_data():
    """
    從 Dropbox 下載 PubMed 200k train 資料集
    """
    # 將 Dropbox 連結轉換為直接下載連結
    url = "https://www.dropbox.com/s/miyb2awm2esrcpk/pubmed%20220%20train.txt?dl=1"
    output_file = "pubmed_220_train.txt"

    if os.path.exists(output_file):
        print(f"{output_file} 已存在，跳過下載")
        return output_file

    print(f"正在下載資料集從 {url}...")
    response = requests.get(url, stream=True)

    if response.status_code == 200:
        with open(output_file, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"下載完成！檔案儲存為 {output_file}")
        return output_file
    else:
        print(f"下載失敗，狀態碼：{response.status_code}")
        return None


if __name__ == "__main__":
    download_pubmed_data()
