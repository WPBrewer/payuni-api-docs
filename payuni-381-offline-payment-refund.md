<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/381
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>非信用卡退款轉匯(請求頁面)</font>
##### 簡要描述

- PAYUNi平台提供非信用卡支付方式的退款功能，僅支援部分支付方式，請參考下方支付方式參數。
- 退款天期限制：付款完成後需於180天內退款。
- 買方退款發動後，PAYUNi會於隔日進行商店UNi帳戶扣款及匯款至商店提供的買方銀行帳號，約2~3個工作天到帳。
- 買方身分證號或統編需與銀行留存的帳號持有人相同。
- 發動退款當日商店可執行取消退款，隔日則不可取消退款。
- 若正向交易尚未撥款入帳，則會於買方退款發動日隔日主動撥款。
- 執行請求非信用卡退款轉匯頁結果，將Notify至原交易所指定之NotifyURL。
- 會員須向PAYUNi提出申請，審核開通且綁定幕後IP即可使用。
- 提醒您此服務需額外收取轉帳退款手續費，詳見官網費用一覽說明。

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/offline_payment/refund`
- 正式區：` https://api.payuni.com.tw/api/offline_payment/refund`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 測試區測試說明
- 測試區為方便測試，會於發動後立即執行UNi帳戶扣款及模擬匯款處理完成。(此與正式環境實際處理時間不同，正式環境請參考上方簡要描述)

##### 請求参数
- Y=必要；C=選填

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | 加密字串 |請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | 加密 Hash | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |


| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| TradeNo | Y | string | Uni序號 |  |
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| PaymentType | Y | int | 支付方式 | 2=ATM轉帳<br>3=超商代碼 |
| RefundAmt | Y | int | 退款金額 | 退款金額須在訂單金額之內　|
| ReturnURL | C | string | 完成後返回指定網址<br>若空值則呈現結果頁 |格式: 完整網址<br>僅限80與443 port |
| BackURL | C | string | 返回商店按鈕網址<br>點擊後返回指定網址 | 格式: 完整網址<br>僅限80與443 port |

##### 返回參數
- 系統將依訂單建立時所帶的 notifyURL 傳送退款轉匯結果Notify（若有 returnURL，內容相同）。

| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=退款轉匯請求接收成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/78 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/78 "錯誤代碼") |
| Message | 狀態說明 | SUCCESS=退款轉匯請求接收成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/78 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 |  |
| TradeNo | UNi序號 | 　　|
| RefundAmt | 退款金額 | 　　|
| PaymentType | 支付工具 | 2=ATM轉帳<br>3=超商代碼 |
| EstimatedRefundDate | UNi帳戶扣款日期 | 例：2023-07-20<br>若失敗則固定回 0000-00-00　|

##### 退款轉匯結果Notify
- 退款轉匯實際匯出結果，將Notify至原交易所指定之NotifyURL

| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| MerID | 商店代號 | 　　|
| Version | 版本 | 依原交易版本號 |
| EncryptInfo | 加密字串 | 請參考 <a href="/docs/web/#/7/29" target="_blank">資料加解密</a> |
| HashInfo | 加密 Hash | 請參考 <a href="/docs/web/#/7/29" target="_blank">資料加解密</a> |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=退款轉匯處理成功<br> FAIL=退款轉匯失敗 |
| Message | 狀態說明 | SUCCESS=退款轉匯處理成功<br> FAIL=退款轉匯失敗 |
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 |  |
| TradeNo | UNi序號 | 　　|
| RefundAmt | 退款金額 | 　　|
| PaymentType | 支付工具 | 2=ATM轉帳<br>3=超商代碼 |
| RefundStatus | 退款轉匯結果 | 1=轉匯成功<br>2=轉匯失敗　|
| BankDate | 實際到帳日 | 例：2023-07-20<br>若失敗則為 -　|
