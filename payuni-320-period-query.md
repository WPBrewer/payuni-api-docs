<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/320
> 版本：Ver1.0 ｜ 擷取日期：2026-12-19



# <font color=5c3A93>續期收款訂單查詢</font>

##### 簡要描述

- 查詢續期收款訂單，包含訂單扣款總期數與已扣款期數以及每期扣款排程。


##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`


-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/period/query`
- 正式區：` https://api.payuni.com.tw/api/period/query`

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
| PeriodTradeNo | Y | string |續期收款單號  | 　　|





##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/318 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>若失敗請參考>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/318 "錯誤代碼") |
| Message | 狀態說明 | 成功=續期收款狀態修改成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/318 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| MerTradeNo|商店訂單編號 |  　|
|PeriodTradeNo | 續期收款單號 | 　　|
|PeriodType | 扣款週期 |week=每週<br>month=每月<br>year=每年<br>self=自訂扣款日期 　　|
|PeriodDate | 扣款日期 |1.扣款日期<br>week=1~7 ,代表星期一~日<br>month=1~31，代表每月1號~31號<br>year=YYYY-MM-DD，此欄位值為2023-09-22代表2023年起，每年的9月22日執行扣款<br>2.每月授權若當月沒該日期則由該月最後一天為扣款日<br>3.商店為自訂扣款日期此欄回傳空值 |
| TotalTimes| 扣款總期數 | 　　|
| AlreadyTimes| 已扣款期數 | 　　|
| Result| 明細資料 | 　　|

- ** <font color=red>由於可能多筆紀錄，故回傳資料統一為 Result 陣列</font>** (由 0 開始)



#####Result參數說明
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
|Period |期數 | 　　|
|ExpAuthDT |扣款日期 | 　　|
|TradeNo |UNI序號 |未授權期數此欄顯示- 　　|
|SubPeriodNo |續期訂單編號 |未授權期數此欄顯示空值 　　|
|Amt |扣款金額 | 　　|
|AuthCode |授權碼 | 未授權期數此欄顯示空值　　|
|StatusDesc |回應說明 | 　　|
|UpdateTime |異動時間 | 　　|


- Result參數範例

Status=SUCCESS&Message=查詢明細資料成功&MerID=U09243164&MerTradeNo=20240123112919gmwVbL&PeriodTradeNo=20240123112904w7Kuvj&PeriodType=week&PeriodDate=2&TotalTimes=5&AlreadyTimes=1&<font color=red>Result[0][Period]=1&Result[0][ExpAuthDT]=2024-01-23+11:29:28&Result[0][TradeNo]=1705980559756516957&Result[0][SubPeriodNo]=20240123112919gmwVbL_1&Result[0][Amt]=5&Result[0][AuthCode]=000000&Result[0][StatusDesc]=授權完成&Result[0][UpdateTime]=2024-01-23+11:29:28&Result[1][Period]=2&Result[1][ExpAuthDT]=2024-01-30+00:00:00&Result[1][TradeNo]=-&Result[1][SubPeriodNo]=&Result[1][Amt]=66&Result[1][AuthCode]=&Result[1][StatusDesc]=排程中&Result[1][UpdateTime]=2024-01-23+11:29:28&Result[2][Period]=3&Result[2][ExpAuthDT]=2024-02-06+00:00:00&Result[2][TradeNo]=-&Result[2][SubPeriodNo]=&Result[2][Amt]=66&Result[2][AuthCode]=&Result[2][StatusDesc]=排程中&Result[2][UpdateTime]=2024-01-23+11:29:28&Result[3][Period]=4&Result[3][ExpAuthDT]=2024-02-13+00:00:00&Result[3][TradeNo]=-&Result[3][SubPeriodNo]=&Result[3][Amt]=66&Result[3][AuthCode]=&Result[3][StatusDesc]=排程中&Result[3][UpdateTime]=2024-01-23+11:29:28&Result[4][Period]=5&Result[4][ExpAuthDT]=2024-02-20+00:00:00&Result[4][TradeNo]=-&Result[4][SubPeriodNo]=&Result[4][Amt]=66&Result[4][AuthCode]=&Result[4][StatusDesc]=排程中&Result[4][UpdateTime]=2024-01-23+11:29:28</font>

上述為範例，排程中的訂單系統會固定每日執行，當下查詢時，續期收款訂單會顯示為最新狀態，並且已執行的時間也會同步更新

##### 每期授權通知

| 續期收款每期授權 |
| ----- |
| 每期授權會以Notify通知結果，請參考 [每期授權通知](https://docs.payuni.com.tw/web/#/7/306 "每期授權通知") |


