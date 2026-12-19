<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/344
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>訂單電子發票開立結果通知</font>

##### 簡要描述

若商店於交易API有帶入NotifyURL，或PAYUNi後臺串接設定有設定NotifyURL時，則可透過此Notify機制，接收電子發票的更新資訊。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，完成商店設定電子發票服務
- 於PAYUNi平台 > 商店清單 > 串接設定 > 設定 Notify URL
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

##### 返回參數 (Payuni系統 → 商店)

| 參數 | 說明 |型態 |  備註 |
| --- | --- | --- | --- |
| Status | 狀態 | String | SUCCESS成功，其餘失敗 |
| MerID | 商店代號| String |  |
| Version | 版本號 | String | 依交易版本號 |
| EncryptInfo | 加密字串 | String  | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |
| HashInfo | 驗證字串 | String  | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |


| 參數 (EncryptInfo) | 類型 | 說明 | 備註 |
| --- | --- | --- | --- |
| Status  | String | 狀態 | SUCCESS 為成功，FAIL為失敗 |
| Message | String | 說明 | 原因 |
| MerID   | String | 商店代號 |  |
| TradeNo | String | 自訂編號 |  |
| MerTradeNo | String  | 原商店自訂編號 |  |
| TradeAmt | int | 訂單金額 | 等同開立發票金額 |
| InvoiceNotifyType | int | 發票類別 | C0401=開立發票<br>C0501=作廢發票<br> |
| InvoiceInfo | String | 發票資訊 |  3J0002=手機條碼<br>CQ0001=自然人憑證<br>amego=會員載具<br>Donate=捐贈發票<br>Company=公司發票<br>|
| InvoiceStatus | int | 發票狀態 | 1=成功(Status=SUCCESS)<br>2=失敗(包含開立或作廢失敗Status=FAIL)<br>5=已作廢(Status=SUCCESS)<br> |
| InvoiceNo | String | 發票號碼 | Status為SUCCESS時回覆 |
| InvoiceRandom | String | 發票隨機碼 | Status為SUCCESS時回覆 |
| InvoiceTime | String | 開立發票日期時間 | Status為SUCCESS時回覆 |
| TaxType | int | 課稅別 | 1=應稅 |
| SalesAmt | int | 未稅金額 | Status為SUCCESS時回覆 |
| Barcode | String | 電子發票條碼內容 | Status為SUCCESS時回覆 |
| QrcodeLeft | String | 左側Qrcode | Status為SUCCESS時回覆 |
| QrcodeRight | String | 右側Qrcode | Status為SUCCESS時回覆 |






