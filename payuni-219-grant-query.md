<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/219
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>撥款查詢</font>

##### 簡要描述

- 撥款查詢可供商店查詢撥款當日所有撥款訂單的明細。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------

##### 交易查詢流程
<img src="https://imgur.com/u3MjYRM.png">

-------------------------------------------


##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/trade/grant_query`
- 正式區：` https://api.payuni.com.tw/api/trade/grant_query`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。


##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 請求参数
- Y=必要；C=選填

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| QueryDate | Y | string | 日期 | 格式:YYYY-MM-DD </br><font color=red>查詢資料:僅限查詢30天內資料</font> |
| Page | C | integer | 頁碼 | 每頁固定回傳500筆</br> 預設為第1頁  |

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/220 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

- ** <font color=red>由於可能多筆紀錄，故回傳資料統一為 Result 陣列</font>** (由 0 開始)

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/220 "錯誤代碼") |
| Message | 狀態說明 | 查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/220 "錯誤代碼") |
| TradeDate | 入帳日期 |   |
| MerTradeNo | 商店訂單編號 |   |
| TradeNo | UNI序號 |   |
| MerID | 商店代號 |   |
| PaymentType | 支付方式 |   |
| BankChannel | 收款通路 |   |
| PaymentDate | 付款(退款)日期 |   |
| PaymentInfo | 付款資訊 |   |
| ExecuteAmt | 執行金額 |   |
| Fee | 手續費 |   |
| Action | 執行方式 |   |
| FundsAmt | 入帳金額 |   |
| Type | 類別 | 入帳或出帳  |

| 分頁資訊<br>(PageInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Current | 目前分頁 |  |
| Total | 總頁數 |   | |





