<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/311
> 版本：Ver1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>續期收款狀態修改</font>

##### 簡要描述

- 提供尚未授權的續期收款訂單，商店可依據需求修改整筆訂單狀態或指定某期訂單狀態。
- 整筆訂單執行狀態說明:
1.原訂單暫停，可修改狀態【啟用】、【終止】；暫停後再次啟用將於最近一期開始授權。
2.原訂單啟用，可修改狀態【暫停】、【終止】
3.原訂單為終止，整筆訂單無法再次啟用、暫停
- 指定某期數執行狀態說明:
1.某期數原狀態為暫停，可修改狀態【啟用】；暫停後再次啟用將於最近一期開始授權。
2.某期數原狀態為啟用，可修改狀態【暫停】
3.某期數原狀態重新授權，僅可修改狀態【重新授權】

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`


-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/period/mdfStatus`
- 正式區：` https://api.payuni.com.tw/api/period/mdfStatus`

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
| ReviseTradeStatus | Y | string | 修改訂單狀態 |一.修改整筆訂單狀態請全小寫傳入<br>暫停=suspend  啟用=restart   終止=end<br>二.整筆訂單執行狀態說明:<br>1.原訂單為暫停,可修改狀態【啟用】、【終止】；暫停後再次啟用將於最近一期開始授權。<br>2.原訂單為啟用，可修改狀態【暫停】、【終止】<br>3.原訂單為終止，整筆訂單無法再次啟用、暫停<br>三.修改指定某期數訂單狀態(須帶入修改期數編號)請全小寫傳入<br>暫停=suspend 啟用=restart 重新授權=reauth<br>四.指定某期數執行狀態說明:<br>1.某期數原狀態為暫停，可修改狀態【啟用】；暫停後再次啟用將於最近一期開始授權<br>2.某期數原狀態為啟用，可修改狀態【暫停】<br>3.某期數原狀態重新授權，僅可修改狀態【重新授權】 　　|
| MerTradeNo | C | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9-] |
|PeriodTradeNo| Y | string | 續期收款單號 |　|
|PeriodOrderNo | C |int| 修改期數編號|1.修改指定某期數訂單狀態須帶入編號<br>舉例 : 修改期數6請帶入6<br>2.修改期數僅單筆執行；若有二筆以上請分開執行。<br>   |





##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/310 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>若失敗請參考>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/310 "錯誤代碼") |
| Message | 狀態說明 | 成功=續期收款狀態修改成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/310 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| MerTradeNo|商店訂單編號 | 限制長度: 25 <br>格式: [A-Za-z0-9-] 　|
|PeriodTradeNo | 續期收款單號 | 　　|
|TradeNo | UNI序號 |僅重新授權成功回傳此欄位 |
| PeriodOrderNo| 續期訂單編號 | 僅重新授權成功回傳此欄位　　|


##### 每期授權通知

| 續期收款每期授權 |
| ----- |
| 每期授權會以Notify通知結果，請參考 [每期授權通知](https://docs.payuni.com.tw/web/#/7/306 "每期授權通知") |

