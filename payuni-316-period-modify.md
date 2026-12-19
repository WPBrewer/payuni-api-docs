<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/316
> 版本：Ver1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>續期收款訂單內容修改</font>

##### 簡要描述

- 提供尚未授權的續期收款訂單，商店可依據需求修改訂單內容，包含金額、扣款週期與期數。


##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`


-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/period/Modify`
- 正式區：` https://api.payuni.com.tw/api/period/Modify`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。



##### 請求參數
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
| PayerName | C | string | 付款人姓名 |　　|
| PayerPhone | C | int | 付款人電話 |　　|
| PayerEmail| C | string | 付款人Email |　　|
|PeriodTradeNo| Y | string | 續期收款單號 |　|
|PeriodAmt| C | int | 每期金額 |　|
|FAmt| C | int | 首期金額 |　|
|PeriodType| C | string | 扣款週期 |week=每週<br>month=每月<br>year=每年<br>若商店原訂單使用扣款週期，修改不可帶入自訂扣款日期　|
|PeriodDate| C | string | 扣款日期 |1.依扣款週期帶入指定值<br>2.week請帶入數字1~7其中一個,代表星期一~日<br>3.month請帶入數字1~31其中一個,代表每月1號~31號，若當月沒該日期則由該月最後一天做為扣款日期<br>4.year請帶入YYYY-MM-DD,例：2023-09-22代表2023年起，每年的9月22日執行扣款<br>5.若商店原訂單使用自訂扣款設定無須帶入此參數<br>6.修改扣款日期當天不作扣款，週期會以下一個扣款週期開始計算。舉例:今日1/19修改month=19，修改後最新一期授權日為2/19 <br>7.若商店原訂單使用扣款日期，修改不可帶入自訂扣款日期　|
|PeriodTimes| C | string | 扣款期數 | 1.執行信用卡扣款交易的次數<br>2.若商店原訂單使用扣款期數，修改不可帶入自訂扣款日期　|
|DateList| C | string | 扣款日期列表(自訂扣款日期) |1.修改不可帶入已授權日或當天為扣款日期<br>2.原訂單使用自訂扣款日期。修改僅可帶入此參數　|






##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/317 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>若失敗請參考>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/317 "錯誤代碼") |
| Message | 狀態說明 | 成功=續期收款訂單修改成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/317 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| PayerName | 付款人姓名 | 　　|
| PayerPhone |付款人電話  | 　　|
|PayerEmail  |付款人Email  | 　　|
| MerTradeNo|商店訂單編號 | 　|
|PeriodTradeNo | 續期收款單號 | 　　|
|PeriodAmt | 每期金額 | |
| FAmt| 首期金額 | 　|
| DateList| 扣款日期列表 | 待授權的日期列表　|

##### 每期授權通知

| 續期收款每期授權 |
| ----- |
| 每期授權會以Notify通知結果，請參考 [每期授權通知](https://docs.payuni.com.tw/web/#/7/306 "每期授權通知") |

