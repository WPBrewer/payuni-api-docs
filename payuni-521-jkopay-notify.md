<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/521
> 版本：Ver 1.1 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>街口支付幕後 Notify</font>

##### 簡要描述

- 本文件為街口支付幕後 Notify 說明，當使用街口支付幕後交易完成後，將返回參數 Noitfy 至指定網址。

##### 返回方式
- Form Post

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>UNKNOWN=等待授權結果逾期<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/387 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.1 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/387 "錯誤代碼")|
| Message | 狀態說明 | 成功=交易成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/387 "錯誤代碼")<br/>UNKNOWN=系統忙碌中，尚未確認交易結果|
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] 　　|
| Gateway | 閘道 | 1=單串　|
| TradeNo | PAYUNi訂單編號 | 　　|
| TradeAmt | 訂單金額 | 　　|
| JKoTradeNo | JKoPay交易號碼  |  |
| JKoStrCupAmt | 店家街口券折抵  |  |
| JKoChannel | 支付工具  | account=儲值帳戶<br>bank=銀行帳戶<br>creditcard=信用卡 |
| TradeStatus | 訂單狀態 | 0=建立<br>1=成功<br>2=失敗 |
| PaymentType | 支付工具 | 11=JKoPay |
| PayTime | 付款日期時間 | 格式: YYYY-MM-DD HH:II:SS |

當該交易有使用優惠劵核銷
將回傳以下參數：

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| PromoCode | 優惠碼 | |
| DiscountAmt | 折扣金額 | 　|
| OrderAmt | 原訂單金額 | 　|
| CouponFee | 核銷費 |  |
| CampaignName | 活動名稱 |  |
| CampaignNo | 活動序號 |  |
| CouponName  | 優惠劵名稱 | |
| CouponNo | 優惠劵序號 | | |

若有開啟物流功能時，使用街口支付幕後API做純門市取貨/純送貨到宅(即取貨不付款)
將回傳以下參數：

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| ShipTradeNo | UNi物流序號 | |
| ServiceType | 取件方式 | 固定為3=取貨不付款　|
| LgsType | 物流型態 | B2C=大宗寄倉<br>C2C=店到店<br>HOME=黑貓宅配　|
| GoodsType | 寄件型態 | 1=常溫，2=冷凍, 3=冷藏 |
| ShipType | 通路類別 | 1=7-ELEVEN，2=黑貓宅配 |
| ShipAmt | 取貨付款金額 | 固定為0 |
| Consignee  | 取件人姓名 | |
| ConsigneeMail | 取件人電子信箱 | |
| ConsigneeMobile | 取件人手機號碼 | 　|

| 超商取貨不付款<br>(ShipType=1) | 說明 | 備註 |
| ----- | ----- | ----- |
| StoreID  | 取件門市代碼 | 例如：916712　|
| StoreName | 取件門市名稱 | 　　|
| StoreAddr | 取件門市地址 | 　　|

| 黑貓宅配取貨不付款<br>(ShipType=2) | 說明 | 備註 |
| ----- | ----- | ----- |
| ConsigneeAddress | 收件人地址 | 　|
| DeliveryTimeTag | 希望配達時段 | 01=13時前<br>02=14-18時<br>04=不指定 |

