<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/350
> 版本：Ver 1.1 ｜ 擷取日期：2026-12-19


# <font color=5c3A93>AFTEE幕後</font>

##### 簡要描述

- PAYUNi平台提供AFTEE先享後付單串機制，可滿足幕後交易，會員須向PAYUNi提出申請，審核開通且綁定IP即可使用。

##### 串接前置作業

- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 請於左方目錄相關文件及申請書下載，下載申請表單向PAYUNi提出機制申請與綁定IP，審核通過後即可串接。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`


##### AFTEE幕後交易流程

<img src="https://i.imgur.com/wA45b8r.png">

- 注意事項：
AFTEE付款金額需介於$20至$49,999元之間。


-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/aftee_direct`
- 正式區：` https://api.payuni.com.tw//api/aftee_direct`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 測試區測試ID
- 測試模式中僅接受下述電話號碼
- 消費者非AFTEE會員：0909999981
- 消費者是AFTEE會員：0909999991 密碼：Password1234

##### 請求参数
- Y=必要；C=選填

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.1 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列")|
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| MerTradeNo | Y | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-]<br> 10分鐘內不可重複|
| TradeAmt | Y | int | 訂單金額 | 請參考[訂單金額限制說明](https://docs.payuni.com.tw/web/#/7/170 "訂單金額限制說明")　|
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| NotifyURL | C | string | 背景通知網址<br>將交易資料通知指定網址，僅於平台點選補觸發時，及收到回覆為UNKNOWN時後續通知交易結果使用 | 格式: 完整網址<br>僅限80與443 port |
| UsrMail | C | string | 消費者信箱 | 格式: 信箱格式<br>若有開啟物流功能時為必填，將視為物流收件人信箱 |
| ProdDesc | Y | string | 商品說明 | 長度限制: 550，若超出則系統將自動截斷移除<br> 格式: 可透過半形分號(;)帶入多個敘述 |
| ReturnURL | C | string | 返回指定網址<br> | 格式: 完整網址 |
| DeepLinkURL | C | string | 可打開特定的應用內容，包含APP、網站等。<br> | 格式: 完整網址<br>此欄位有值時不會觸發ReturnURL |
| BuyerHash | C | string | 買方會員Token Hash | 帶入買方 Token Hash 可完成買方驗證及交易綁定於此買方會員<br>若商店啟用開放交易金額上限，且交易金額大於訂單金額限制時，此欄位為必填<br>買方 Token Hash取得方式：請先使用 [整合式支付頁 UNiPaypage (UPP)](https://docs.payuni.com.tw/web/#/7/34 "整合式支付頁 UNiPaypage (UPP)")帶入BuyerToken參數，消費者完成買方註冊或登入且交易完成後取得 |
| CarrierType | Y,C | string | 發票載具類別 | 如需開立發票此參數必帶，無須開立則不用帶此參數。<br>3J0002 = 手機條碼<br>CQ0001 = 自然人憑證<br>amego = 會員載具<br>Donate = 捐贈碼<br>Company = 公司發票<br> |
| CarrierInfo | Y,C | string | 載具內容 | 當 CarrierType 為3J0002、CQ0001、Donate、Company 時,此欄必需填入對應資訊。<br>例如：CarrierType=3J0002時，CarrierInfo需填手機條碼(含/)<br>CarrierType=CQ0001時，CarrierInfo需填自然人憑證<br>CarrierType=Donate時，CarrierInfo需填捐贈碼<br>CarrierType=Company時，CarrierInfo需填統編<br>CarrierType=amego時，此欄位免填 |
| InvBuyerName | Y,C | string | 買方名稱或公司抬頭 | 當 CarrierType 有帶參數時，此欄位必填。 |

以下欄位僅適用於特定合作情境，請依照與平台協議內容傳遞以下參數，若無請帶空字串。
- 運費：若該筆訂單包含運費或其他向消費者收取之費用，請視為一項商品列出；若免運，亦作為一項商品列出並將金額填為 0。<br>範例：ItemID: 91XXX06-75, ItemName: 假日配送費, ItemCategory: 運費, ItemCount: 1, ItemPrice: 75
- 折扣、點數、優惠券：若該筆訂單有使用折扣、點數或優惠券等折抵項目，請視為一項商品並以負值列示。<br>範例：ItemID: PointsRedeem, ItemName: 優惠折抵, ItemCategory: discount, ItemCount: 1, ItemPrice: -20
- 金額檢核：所有商品項目（含商品、折扣、運費）之 ItemCount * ItemPrice 總和，必須等於訂單總金額 TradeAmt。

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| UserNo | C | string | 付款人識別碼 | 格式：半形英文或數字，不含空白鍵，商店用以識別該筆交易所屬付款人的唯一值。|
| CustName | C | string | 付款人姓名 | 格式：100 字以內文字，該筆交易所屬付款人姓名 |
| PhoneNo | C | String | 付款人手機號碼 | 格式：09 開頭 10 位半形數字，該筆交易所屬付款人手機號碼 |
| Addr | C | String | 付款人地址 | 格式：255 字以内文字，該筆交易所屬付款人地址 |
| AddInfoCode | C | String | 專案合作代碼 | 4 位文字，由AFTEE提供。 |
| DestCustName | C | String | 收件姓名 | 100 字以內文字 |
| DestAddr | C | String | 收件地址 | 255 字以内文字<br>不含空白鍵<br>若為超商取貨，請填寫超商名稱(7-11/全家/萊爾富/OK)，如:7-11台北市信義區松智路1號|
| DestTel | C | String | 收件電話號碼 | 0 開頭 9～10 位數的半形數字（市話須包含區碼） |
| ItemID | C | String | 商家商品 ID | 半形英文或數字（100字以内）不含空白鍵 ，複數商品請用,分隔|
| ItemName | C | String | 商品名稱 | 100 字以內文字不含空白鍵 ，複數商品請用,分隔 |
| ItemCategory | C | String | 商品類別 | 100 字以內文字不含空白鍵 ，複數商品請用,分隔 |
| ItemCount | C | String | 個數 | 1 以上不超過 5 位數的整数（不需補零）。例如：12並非00012 ，複數商品請用,分隔|
| ItemPrice | C | String | 商品單價 | 0 或不超過 6 位數的整數（不需補零）。例如：12並非000012 ，複數商品請用,分隔|

若有開啟優惠劵功能時，使用優惠碼於幕後API
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| PromoCode | Y | string | 優惠碼 |  |
| DiscountAmt | Y | int | 折扣金額 |  |
| OrderAmt | Y | int | 原訂單金額 |  |
| CouponNotifyURL | C | string | 優惠劵發劵背景通知網址 | 　|

若有開啟物流功能時，使用AFTEE幕後API做純門市取貨/純送貨到宅(即取貨不付款)
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| ServiceType | Y | string | 取件方式 | 固定為3=取貨不付款 |
| Consignee | Y | string | 取件人姓名 | 限制長度：10<br>中文5個字，英文10個字 (請填寫真實姓名，超商取件時核對身分使用) |
| ConsigneeMobile | Y | string | 取件人手機號碼 | 限填手機號碼09開頭，半形數字(請填寫真實手機號碼，包裹到店通知與超商取件時核對身分使用)　|
| LgsType | Y | string | 物流型態 | B2C=大宗寄倉<br>C2C=店到店<br>HOME=黑貓宅配　|
| GoodsType | Y | Int | 寄件型態 | 1=常溫，2=冷凍, 3=冷藏<br>僅黑貓宅配支援冷藏溫層　|
| ShipType | Y | Int | 通路類別 |1=7-ELEVEN, 2=黑貓宅配 |

| 超商取貨不付款<br>(ShipType=1) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| StoreID  | Y | string | 取件門市代碼 | 例如：916712　|

| 黑貓宅配取貨不付款<br>(ShipType=2) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| ConsigneeTelAreaCode | C | string | 收件人電話區碼 | 至少2碼、最多3碼數字 |
| ConsigneeTel  | C | string | 收件人電話號碼 | 最多8碼數字 |
| ConsigneeAddress | Y | string | 收件人地址 | 最長120位<br>格式應為：縣市+鄉鎮市區+段弄巷街+號(+樓) |
| DeliveryTimeTag | Y | string | 希望配達時段 | 01=13時前<br>02=14-18時<br>04=不指定 |

備註：有帶ServiceType時，當作貨到不付款，並檢查格式


##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=付款成功<br/>UNAPPROVED=訂單待確認，買家會員資格審查中<br/>OK=審核通過(不代表付款成功)<br/>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/81 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.1 |
| EncryptInfo | 加密字串 | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|
| HashInfo | 加密 Hash | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=付款成功<br/>UNAPPROVED=訂單待確認，買家會員資格審查中<br/>OK=審核通過(不代表付款成功)<br/>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/81 "錯誤代碼")|
| Message | 狀態說明 | 成功=交易成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/81 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] 　　|
| Gateway | 閘道 | 1=單串,2=UPP　|
| TradeNo | PAYUNi訂單編號 | 　　|
| TradeAmt | 訂單金額 | 　　|
| TradeStatus | 訂單狀態 | 0=建立<br>1=成功<br>2=失敗|
| PaymentType | 支付工具 | 7=AFTEE |
| URL | 支付網址 |  ||

若有開啟優惠劵功能時，使用優惠碼於幕後API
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

若有開啟物流功能時，使用AFTEE幕後API做純門市取貨/純送貨到宅(即取貨不付款)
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

