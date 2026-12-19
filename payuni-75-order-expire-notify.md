<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/75
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>訂單付款期限到期通知</font>
##### 返回參數

| 參數 | 說明 | 備註 |
| --- | --- | --- |
| Status | 狀態代碼 | 請參考錯誤代碼<br>[ATM轉帳](https://docs.payuni.com.tw/web/#/7/46)<br>[超商代碼](https://docs.payuni.com.tw/web/#/7/47)<br>[愛金卡 icash Pay](https://docs.payuni.com.tw/web/#/7/70) |
| MerID | 商店代號 | 　　 |
| Version | 版本 | 依交易版本號 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |


| 參數 (EncryptInfo) | 說明 | 備註 |
| --- | --- | --- |
| Status | 狀態代碼 | 請參照錯誤代碼連結 |
| Message | 狀態訊息 | 請參照錯誤代碼連結 |
| MerID | 商店代號 |  |
| TradeNo | UNi序號 |  |
| MerTradeNo | 商店訂單編號 |  |
| PaymentType | 支付方式 | 2=ATM<br>3=超商代碼<br>6=愛金卡(icash Pay)<br>7=後支付(aftee)<br>11=街口支付 |
| TradeAmt | 訂單金額 |  |
| TradeStatus | 付款狀態 | 固定值；4=訂單失效 |
| PayNo | 繳費代碼或是繳費序號 |  |
| CreateTime | 訂單建立日期時間 | 格式 YYYY-MM-DD HH:II:SS |
