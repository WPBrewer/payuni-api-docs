<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/392
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>優惠券全額折抵幕後 API</font>

##### 簡要描述

- PAYUNi平台提供單筆交易使用優惠券全額折抵。
- 若單筆交易使用優惠券折抵後，金額為0，則需使用此API執行交易。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------


##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/coupon_pay`
- 正式區：` https://api.payuni.com.tw/api/coupon_pay`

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
| MerTradeNo | Y | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] <br> <font color=red> 與 TradeNo 擇一</font> |
| TradeAmt | Y | int | 訂單金額 |  |
| Timestamp | Y | int | 時間戳記 | 　　|
| UsrMail | C | string | 消費者信箱 | 格式: 信箱格式。若有開啟物流功能時為必填，將視為物流收件人信箱　　|
| Timestamp | Y | string | 商品說明 | 長度限制: 550，若超出則系統將自動截斷移除<br>格式: 可透過半形分號(;)帶入多個敘述　|
| PromoCode | Y | string | 優惠碼 | 　|
| DiscountAmt | Y | int | 折扣金額 | 　|
| OrderAmt | Y | int | 原訂單金額 | 　|

若有開啟物流功能時，使用此API做純門市取貨/純送貨到宅(即取貨不付款)
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| ServiceType | Y | string | 取件方式 | 固定為3=取貨不付款　|
| Consignee | Y | string | 取件人姓名 | 限制長度：10<br>中文5個字，英文10個字 (請填寫真實姓名，超商取件時核對身分使用) |
| ConsigneeMobile | Y | string | 取件人手機號碼 | 限填手機號碼09開頭，半形數字(請填寫真實手機號碼，包裹到店通知與超商取件時核對身分使用) |
| LgsType | Y | string | 物流型態 | B2C=大宗寄倉<br>C2C=店到店<br>HOME=黑貓宅配　|
| GoodsType | Y | int | 寄件型態 | 1=常溫，2=冷凍, 3=冷藏<br>僅黑貓宅配支援冷藏溫層　|
| ShipType | Y | int | 通路類別 | 1=7-ELEVEN, 2=黑貓宅配　|

| 超商取貨不付款<br>(ShipType=1) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| StoreID | Y | string | 取件門市代碼 | 例如：916712　|

| 黑貓宅配取貨不付款<br>(ShipType=2) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| ConsigneeTelAreaCode | C | string | 收件人電話區碼 | 至少2碼、最多3碼數字　|
| ConsigneeTel | C | string | 收件人電話號碼 | 最多8碼數字　|
| ConsigneeAddress | Y | string | 收件人地址 | 最長120位<br>格式應為：縣市+鄉鎮市區+段弄巷街+號(+樓)　|
| DeliveryTimeTag | Y | string | 希望配達時段 | 01=13時前<br>02=14-18時<br>04=不指定　|

備註：有帶ServiceType時，當作貨到不付款，並檢查格式

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/docs/web/#/7/394 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/docs/web/#/7/394 "錯誤代碼") |
| Message | 狀態說明 | 查詢成功<br> 若失敗請參考  [錯誤代碼](https://docs.payuni.com.tw/docs/web/#/7/394 "錯誤代碼") |
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] |
| TradeAmt | 訂單金額 | 　　|
| TradeNo | UNi序號 | 　　|
| TradeStatus | 訂單狀態 | 1=交易成功<br>2=交易(折抵)失敗　　|
| PaymentType | 支付工具 | 12=優惠劵完全折抵交易 |
| PromoCode | 優惠碼 |  |
| DiscountAmt | 折扣金額 |  |
| OrderAmt | 原訂單金額 |  |
| CouponFee | 核銷費  |  |
| Discount | 折扣金額/%數 |  |
| CampaignName | 活動名稱 |  |
| CampaignNo | 活動序號 |  |
| CouponName | 優惠劵名稱 |  |
| CouponNo | 優惠劵序號 |  | |

若有開啟物流功能時，使用信用卡幕後API做純門市取貨/純送貨到宅(即取貨不付款)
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
