<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/534
> 版本：Ver1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>分期趣請退款(GoGoPay)</font>
##### 簡要描述

- 分期趣交易請退款，可透過此功能向分期趣發動請退款訊息

-------------------------------------------

##### 分期趣流程


-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/gogopay/close`
- 正式區：` https://api.payuni.com.tw/api/gogopay/close`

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
| TradeNo | Y | string | UNi序號 | 　 |
| TradeAmt | Y | int | 訂單金額 |1.新台幣金額<br> 2.數字，無千分位，不接受小數點 |
| TradeAmt | Y | int | 關帳類型 |1=請款<br>-1=取消請款<br>2=退款<br>-2=取消退款  |
| Timestamp | Y | int | 時間戳記 | 格式: time() |

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | 請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/535 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/535 "錯誤代碼") |
| Message | 狀態說明 | 處理成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/535 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| TradeNo | UNi序號 | 　　|
| TradeAmt  | 訂單金額  | 　　|
| GoGoPayInst   | 分期期數  | 　　|
| GoGoPayPeriodAmount    | 分期趣每期金額   | 　　|
| GoGoPayPeriodAmount    | 分期趣每期金額   | 　　|
| TotalAmountWithInterest  | 分期趣付款金額  |1.此為消費者預計支付的總金額(含利息)<br>2.此參數提供商店參考使用  |
| CloseType    | 關帳類型   | 　　|

