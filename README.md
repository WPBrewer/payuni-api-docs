# payuni-api-docs

PAYUNi 官方 ShowDoc 文件（item_id=7）的 Markdown 鏡像。檔案平鋪於 repo 根目錄，命名為 `payuni-{page_id}-{name}.md`。

來源站：[https://docs.payuni.com.tw/web/#/7](https://docs.payuni.com.tw/web/#/7)

每份文件開頭有來源標頭（原始網址、`page_title` 版本、擷取日期）。正文來自 ShowDoc `page_content`，並去掉開頭的 `[TOC]`。API 回傳的 HTML entity（例如 `&#039;`）維持原樣。

## 重新同步

需要 Python 3，只用標準庫：

```bash
python3 scripts/sync.py
```

腳本會：

1. `POST https://docs.payuni.com.tw/server/index.php?s=/api/item/info`（`item_id=7`）列出目錄
2. 對每個 `page_id` `POST ...?s=/api/page/info` 取回原文
3. 覆寫有變的頁、新增官方有但 repo 沒有的頁
4. 列出 repo 有、官方目錄已無的頁，**不刪檔**
5. 內容沒變的頁保留原本擷取日期，所以重跑應為 no-op

結束時會印出 updated / added / unchanged / gone_from_site / failed。

單頁來源格式：`https://docs.payuni.com.tw/web/#/7/{page_id}`
