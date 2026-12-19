<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/331
> 版本：Ver1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>續期收款卡號修改-支付頁</font>

##### 簡要描述

- 消費者若有卡號過期、額度不足...等需要更換卡號，商店可透過幕前修改信用卡號與到期日。
- 本文件提供會員可透過平台支付頁方式修改續期收款卡號與到期日服務。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 登入PAYUNi平台後於取得協助目錄下可下載申請表單向PAYUNi提出機制申請，審核通過後即可串接。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

##### 支付項目

| 支付項目 | 支援與說明 |
| ----- | ----- |
| 信用卡 |  一次付清：包含國內卡、國外卡

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/period/exchange`
- 正式區：` https://api.payuni.com.tw/api/period/exchange`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 測試區信用卡測試卡號
- 一次付清：4147631000000001，3560511000000001
- 卡號到期日及背面末三碼可任意填入

##### 請求參數
- Y=必要；C=選填
- 若未帶任何支付工具參數，則依據後台之開啟項目決定付款頁面啟用項目

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |


| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| PeriodTradeNo | Y | string | 續期收款單號 | 　　|
|APIType  | Y | int | 續期收款卡號修改-支付頁=1  |1.APIType=1 ，提供續期收款-變更卡號頁URL提供消費者變更；指定網址僅限使用一次、若要再次修改卡號資訊請重新發動修改。<br>2.連結有效時間60分；連結超過有效期限則無效；請重新發動修改。<br>　　|
| cardholder | C | int | 啟用信用卡3D交易時需輸入持卡人英文名稱，供發卡行驗證 | 預設不啟用<br>1=啟用 |



##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/328 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>若失敗請參考>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/328 "錯誤代碼") |
| Message | 狀態說明 | 成功=變更信用卡資訊成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/328 "錯誤代碼") |
|MerID | 商店代號 | 　　|
|PeriodTradeNo | 續期收款單號 | 　　|
|MerTradeNo | 商店訂單編號 |此為修改信用卡資訊帶入原商店訂單編號_隨機碼，方便商店區分。<br/>舉例:商店訂單編號為20240326092039gQkK4N_c5UrR，原商店訂單編號則是20240326092039gQkK4N <br/>　　|
|TradeNo | UNI序號 | 　　|
|OriginalMerTradeNo| 原商店訂單編號 | 　　|
|AuthAmt|授權金額 | 　　|
|Card6No|卡號前六碼 | 　　|
|Card4No|卡號後四碼| 　　|
|CardExpired|信用卡有效日期| 　　|
|AuthTime|授權時間| 　　|
|AuthDay|授權日期| 　　|
|ResCode|回應碼| 　　|
|ResCodeMsg|授權碼| 　　|
|AuthBank|授權銀行(名稱)| 　　|
|CardBank|發卡銀行(代碼)| 　　|
|AuthType|授權類型|1=信用卡一次付清 　　|



##### 每期授權通知

| 續期收款每期授權 |
| ----- |
| 每期授權會以Notify通知結果，請參考 [每期授權通知](https://docs.payuni.com.tw/web/#/7/306 "每期授權通知") |

