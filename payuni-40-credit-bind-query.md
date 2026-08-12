<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/40
> 版本：Ver 1.0 ｜ 擷取日期：2026-08-12

# <font color=5c3A93>信用卡Token查詢(約定)(CREDIT)</font>

##### 簡要描述

- 已綁定之信用卡Token查詢 (約定)

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------

##### 信用卡Token查詢流程
<img src="https://i.imgur.com/cBq3wGb.png">

-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/credit_bind/query`
- 正式區：` https://api.payuni.com.tw/api/credit_bind/query`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 請求参数
- Y=必要；C=選填
- ** <font color=red> CreditToken / CreditHash，請擇一即可</font> **

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| CreditToken | C | string | 信用卡 Token，付款人綁定資料使用，例：會員編號或Email手機等 | 長度限制: 200<br> 格式: [A-Za-z0-9@.#$%_-+] |
| CreditTokenType | C | int | 信用卡 Token 紀錄類型 |1=會員(預設)<br>2=商店<br>使用CreditToken查詢時，未帶此參數則預設為1<br>使用CreditHash查詢時，不須帶此參數  |
| CreditHash | C | int | 信用卡 Token Hash | 長度限制: 64|
| Timestamp | Y | int | 時間戳記 | 格式: time() |



##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/48 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

- ** <font color=red> 由於可能多筆紀錄，故回傳資料統一為 Result 陣列 </font> ** (由 0 開始)


| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/48 "錯誤代碼") |
| Message | 狀態說明 | 查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/48 "錯誤代碼") |
| CreditHash | 約定信用卡 Hash | 　　|
| CreditToken | 信用卡 Token | 長度限制: 200<br> 格式: [A-Za-z0-9@.#$%_-+] |
| CreditTokenType | 信用卡 Token 紀錄類型 |1=會員<br>2=商店 |
| CreditTokenExpired | Token 有效日期 | 格式: MMYY |
| CreditTokenStatus | Token 狀態 | 1=正常<br>3=刪除<br>4=逾期
| Card6No | 信用卡前六碼 | 　　|
| Card4No | 信用卡後四碼 | 　　|
| CardExpiredDT | 信用卡有效日期 | 格式: MMYY|
