<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/306
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>續期收款-每期授權完成通知</font>

##### 簡要描述

- 於建立續期訂單後，PAYUNi將於續期訂單指定的日期進行授權，每期的授權結果將以Notify方式回至續期訂單指定的NotifyURL。


##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

| 如何建立續期收款訂單 |
| ----- |
| 請參考 [續期收款-支付頁](https://docs.payuni.com.tw/web/#/7/305 "續期收款-支付頁")、[續期收款幕後](https://docs.payuni.com.tw/web/#/7/329 "續期收款幕後") |



##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | 請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/30 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 |SUCCESS=成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼") |
| Message | 狀態訊息 |授權成功=信用卡授權成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")    |
| MerchantId | 商店代號 |  |
| AuthTime | 授權時間|格式: HHIISS  |
| AuthDay | 授權日期|格式: YYYYMMDD |
| ProdDesc | 商品說明|長度限制: 500<br>格式:可透過半形分號(;)帶入多個敘述" |
| MerTradeNo | 商店訂單編號|限制長度: 25<br>格式: [A-Za-z0-9-]    |
| PeriodTradeNo | 續期收款單號|商店與消費者約定交易，成立一筆續期收款單號；一筆續期收款單號將會有多期扣款。 |
| TradeNo | UNI序號 |  |
|PeriodOrderNo | 續期訂單編號 |商店訂單編號_期數；例如:商店訂單編號202311130944165TXNpu ，首期的續期訂單編號為202311130944165TXNpu_1、第二期續期訂單編號202311130944165TXNpu_2  |
| AuthAmt| 授權金額 |  |
| TotalTimes| 扣款總期數 |  |
| ThisPeriod | 本次扣款期數 | 本期是第幾期扣款期數，商店可判定此單還剩幾期 |
| ResCode | 回應碼 | |
| ResCodeMsg | 回應碼敘述 | 　　|
| AuthCode | 授權碼 | 　　|
| AuthBank | 授權銀行(代碼) | 　　|
| AuthBankName | 授權銀行(名稱) | 　　|
| AuthBankName | 授權銀行(名稱) | 　　|
| NextAuthDate| 下次授權日期 | 本期最後一期此欄為空值 |








