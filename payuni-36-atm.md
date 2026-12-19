<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/36
> 版本：Ver 1.3 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>虛擬帳號幕後(ATM)</font>

##### 簡要描述

- PAYUNi平台提供ATM轉帳單串機制，可滿足幕後取號交易。
- 會員須向PAYUNi提出申請且需綁定幕後取號IP，待審核開通後即可使用。

##### 串接前置作業

- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 請於左方目錄相關文件及申請書下載，下載申請表單向PAYUNi提出機制申請與綁定IP，審核通過後即可串接。。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

##### 支付項目

| 支付項目 | 支援與說明 |
| ----- | ----- |
| ATM轉帳 | 支援單繳帳號(一次性虛擬帳號) |

-------------------------------------------

##### ATM轉帳交易流程

- ATM 轉帳幕後交易

<img src="https://imgur.com/YWtW5KW.png">

-------------------------------------------

- ATM 轉帳幕後交易，綁定買方hash
- ※需先透過 UPP API於前景支付頁取得買方hash。

<img src="https://i.imgur.com/0ujt2c5.png">

-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/atm`
- 正式區：` https://api.payuni.com.tw/api/atm`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 測試區ATM轉帳付款完成測試
- 如欲測試付款完成結果，可登入測試區於交易動態明細點選「模擬繳費」按鈕。

##### 請求參數
- Y=必要；C=選填

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.3 |
| EncryptInfo | Y | string | 加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | 加密 Hash | 請參考請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| MerTradeNo | Y | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] <br> 10分鐘內不可重複|
| TradeAmt | Y | int | 訂單金額 | 請參考[訂單金額限制說明](https://docs.payuni.com.tw/web/#/7/170 "訂單金額限制說明")|
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| BankType | Y | string | 銀行(代碼) | 請參考[銀行代碼(數字)](https://docs.payuni.com.tw/web/#/7/50 "銀行代碼(數字)") |
| PaySet | C | int | 繳費帳號類型 | 1=單繳帳號(一次性)(預設)<br> |
| NotifyURL | C | string | 背景通知網址<br>將交易資料通知指定網址 | 格式: 完整網址<br>僅限80與443 port |
| UsrMail | Y,C | string | 消費者信箱 | 格式: 信箱格式<br>若有開啟物流功能時此欄必填，將視為物流收件人信箱 <br>若有開啟電子發票功能且CarrierType=amego時，此欄位必填|
| ProdDesc | Y | string | 商品說明 | 長度限制: 550，若超出則系統將自動截斷移除<br> 格式: 可透過半形分號(;)帶入多個敘述 |
| ExpireDate | C | string | 繳費截止日期 | 格式: YYYY-MM-DD<br>PaySet=1時,最少值為當日,最大值為當日+180天,如未帶此參數預設為當日+7天<br>|
| BuyerHash | C | string | 買方會員Token Hash | 帶入買方 Token Hash 可完成買方驗證及交易綁定於此買方會員<br>若商店啟用開放交易金額上限，且交易金額大於訂單金額限制時，此欄位為必填<br>買方 Token Hash取得方式：請先使用 [整合式支付頁 UNiPaypage (UPP)](https://docs.payuni.com.tw/web/#/7/34 "整合式支付頁 UNiPaypage (UPP)")帶入BuyerToken參數，消費者完成買方註冊或登入且交易完成後取得 |
| CarrierType | Y,C | string | 發票載具類別 | 如需開立發票此參數必帶，無須開立則不用帶此參數。<br>3J0002 = 手機條碼<br>CQ0001 = 自然人憑證<br>amego = 會員載具<br>Donate = 捐贈碼<br>Company = 公司發票<br> |
| CarrierInfo | Y,C | string | 載具內容 | 當 CarrierType 為3J0002、CQ0001、Donate、Company 時,此欄必需填入對應資訊。<br>例如：CarrierType=3J0002時，CarrierInfo需填手機條碼(含/)<br>CarrierType=CQ0001時，CarrierInfo需填自然人憑證<br>CarrierType=Donate時，CarrierInfo需填捐贈碼<br>CarrierType=Company時，CarrierInfo需填統編<br>CarrierType=amego時，此欄位免填 |
| InvBuyerName | Y,C | string | 買方名稱或公司抬頭 | 當 CarrierType 有帶參數時，此欄位必填。 |

若有開啟優惠劵功能時，使用優惠碼於幕後API
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| PromoCode | Y | string | 優惠碼 |  |
| DiscountAmt | Y | int | 折扣金額 |  |
| OrderAmt | Y | int | 原訂單金額 |  |
| CouponNotifyURL | C | string | 優惠劵發劵背景通知網址 | 　|

若有開啟物流功能時，使用虛擬帳號幕後API做純門市取貨/純送貨到宅(即取貨不付款)
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| ServiceType | Y | string | 取件方式 | 固定為3=取貨不付款 |
| Consignee | Y | string | 取件人姓名 | 限制長度：10<br>中文5個字，英文10個字(請填寫真實姓名，超商取件時核對身分使用) |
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

備註：有帶ServiceType時，當作取貨不付款，並檢查格式


##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/46 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.3 |
| EncryptInfo | 加密字串 | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/46 "錯誤代碼") |
| Message | 狀態說明 | (ATM)建立成功=ATM轉帳取號成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/46 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] |
| TradeNo | UNi序號 | 　　|
| TradeAmt | 訂單金額 | 　　|
| TradeStatus | 訂單狀態 | 0=取號成功 |
| PaymentType | 支付工具 | 2=ATM轉帳 |
| BankType | 銀行(代碼) | 請參考[銀行代碼(數字)](https://docs.payuni.com.tw/web/#/7/50 "銀行代碼(數字)") |
| PayNo | 繳費虛擬帳號 | 　　|
| PaySet | 繳費帳號類型 | 1=單繳帳號(一次性)<br> |
| ExpireDate | 繳費截止日期 | 格式: YYYY-MM-DD HH:II:SS <br>|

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

若有開啟物流功能時，使用虛擬帳號幕後API做純門市取貨/純送貨到宅(即取貨不付款)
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
| ConsigneeMobile | 取件人手機號碼 | 　|

| 超商取貨不付款<br>(ShipType=1) | 說明 | 備註 |
| ----- | ----- | ----- |
| PartnerId  | 母代碼 | 　|
| StoreID  | 門市代碼 | 例如：916712　|
| StoreName  | 門市名稱 | 　|
| StoreAddr  | 門市地址 | 　|
| ConsigneeMail | 取件人電子信箱 | <br> |

| 黑貓宅配取貨不付款<br>(ShipType=2) | 說明 | 備註 |
| ----- | ----- | ----- |
| TradeType | 宅配類別 | 固定為1=正物流 |
| ConsigneeTel | 收件人聯絡電話 | 區碼+號碼<br>若有帶時，會回 00-00000000<br>若交易當下沒帶時，則回 -　|
| ConsigneeAddress | 收件人地址 | 　|
| DeliveryTimeTag | 希望配達時段 | 01=13時前<br>02=14-18時<br>04=不指定 |
| ProductTypeId | 商品類別代碼 | 0001=一般食品<br>0002=名特產/甜產<br>0003=酒/油/醋/醬<br>0004=穀物蔬果<br>0005=水產/肉品<br>0006=3C<br>0007=家電<br>0008=服飾配件<br>0009=生活用品<br>0010=美容彩妝<br>0011=保健食品<br>0012=醫療相關用品<br>0013=寵物用品飼料<br>0014=印刷品<br>0015=其他　|
| ProdDesc | 商品名稱 | 　|

