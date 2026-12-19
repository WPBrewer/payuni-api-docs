<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/270
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>下載託運單PDF檔(前景)</font>

##### 簡要描述

- 若已發動過產宅配編號並下載託運單PDF檔(前景)API，但未將取得的託運單PDF檔下載時，可透過本API來補取得託運單PDF檔。
- FileNo序號僅取得當下起算24小時內有效，**超過期限則無法再運用該序號取得託運單PDF檔**。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的物流工具。
- 物流工具：黑貓宅配(含正物流常溫與低溫配送)
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`
-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/home_delivery/download_pdf`
- 正式區：` https://api.payuni.com.tw/api/home_delivery/download_pdf`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
-  Form Post

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。


##### 請求参数
- Y=必要；C=選填


| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Version | Y | String | 版本 | 固定 1.0 |
| EncryptInfo | Y | String | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | String | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo)  | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Timestamp | Y | Int | 時間戳記 | 格式：time() |
| FileNo | Y | String | 檔名序號 | 此為產出宅配出貨編號時會回傳的序號 |
| ShipTradeNo | C | String | UNi物流序號 | 在若須指定檔案內的特定幾筆宅配單，<br>請輸入UNi物流序號<br>多筆則須將UNi物流序號以半形逗號隔開<br>若無須指定，則免帶此參數或帶空值 |


- 備註：
1. 有設定宅配貨態Notify的商店，發動產宅配編號並下載託運單PDF檔API成功時，會發送Notify給商店，Notify內容即包含本次列印的FileNo
2. 打此API的當下會提供託運單PDF檔案


