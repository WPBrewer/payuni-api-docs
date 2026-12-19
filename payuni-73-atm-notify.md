<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/73
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19


# <font color=5c3A93>虛擬帳號付款通知(ATM Notify)</font>

- 於測試區，如欲測試付款完成結果，可登入測試區於交易動態明細點選「模擬繳費」按鈕。

##### 返回參數

| 參數 | 說明 | 備註 |
| --- | --- | --- |
| Status | 狀態代碼 | 請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/46 "錯誤代碼") |
| MerID | 商店代號 | 　　 |
| Version | 版本 | 依交易版本號|
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |


| 參數 (EncryptInfo) | 說明 | 備註 |
| --- | --- | --- |
| Status | 狀態代碼 | 請參照錯誤代碼連結 |
| Message | 狀態訊息 | 請參照錯誤代碼連結 |
| MerID | 商店代號 |  |
| TradeNo | UNi序號 |  |
| MerTradeNo | 商店訂單編號 |  |
| NewMerTradeNo | 新商店訂單編號 | 此參數為錯帳新增或是繳費金額不符所產生的商店訂單 |
| TradeAmt | 訂單金額 |  |
| PayNo | 繳費虛擬帳號 |  |
| PayBank | 付款銀行代碼 | 請參考<br> [銀行代碼(數字)](https://docs.payuni.com.tw/web/#/7/50 "銀行代碼(數字)") |
| PaySet | 繳費帳號類型 | 1=單繳帳號(一次性)<br> |
| Gateway | 交易標記 | 1=幕後API；2=UniPayPage(UPP)；3=一頁收款(UOP)；5=賣場收款(SP) |
| Account5No | 付款帳號末五碼 |  |
| TradeStatus | 付款狀態 | 固定值；1=付款成功 |
| PayTime | 付款日期時間 |  |
