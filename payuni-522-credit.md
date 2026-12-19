<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/522
> 版本：V1.3 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>信用卡幕後Token交易(CREDIT)</font>

##### 簡要描述

PAYUNi平台提供信用卡幕後Token交易機制：
- 當商店與持卡人約定，持卡人同意交易完成後，商店即可透過 PAYUNi 平台綁定信用卡以方便持卡人日後付款(卡號將於 PAYUNi 平台加密存放，商店無法取得完整卡號)。
- 商店需先使用[整合式支付頁 UNiPaypage (UPP)](https://docs.payuni.com.tw/web/#/7/34 "整合式支付頁 UNiPaypage (UPP)")或[信用卡免跳轉支付元件(UNi Embed)](https://docs.payuni.com.tw/web/#/7/511 "信用卡免跳轉支付元件(UNi Embed)")等交易建立API，請持卡人完成首次交易並同意建立此卡號的信用卡Token，交易成功後，商店會取得回傳該信用卡Token的CreditHash。
- 爾後商店只需使用該信用卡Token的CreditHash，透過此API即可進行與持卡人約定之信用卡授權交易。
- 須向PAYUNi提出申請，審核開通且綁定幕後授權IP即可使用。

##### 串接前置作業

- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 請於左方目錄相關文件及申請書下載，下載申請表單向PAYUNi提出信用卡Token機制申請與綁定IP，審核通過後即可串接。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`
- <font color=red>串接此API前，請確認</font>先使用[整合式支付頁 UNiPaypage (UPP)](https://docs.payuni.com.tw/web/#/7/34 "整合式支付頁 UNiPaypage (UPP)")或[信用卡免跳轉支付元件(UNi Embed)](https://docs.payuni.com.tw/web/#/7/511 "信用卡免跳轉支付元件(UNi Embed)")等交易建立API，完成首次交易並<font color=red>取得CreditHash</font>。
-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/credit`
- 正式區：` https://api.payuni.com.tw/api/credit`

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
| Version | Y | string | 版本 | 固定 1.3 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| MerTradeNo | Y | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-]<br> 10分鐘內不可重複|
| TradeAmt | Y | int | 訂單金額 | 請參考 [訂單金額限制說明](https://docs.payuni.com.tw/web/#/7/170 "訂單金額限制說明")　　|
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| CardInst | C | string | 信用卡分期數 | 1=一次(預設)<br/>3,6,9,12,18,24,30=分期數|
| NotifyURL | C | string | 背景通知網址<br>將交易資料通知指定網址，僅於平台點選補觸發時，及收到回覆為UNKNOWN時後續通知交易結果使用 | 格式: 完整網址<br>僅限80與443 port |
| UsrMail | Y,C | string | 消費者信箱 | 格式: 信箱格式<br>若有開啟物流功能時此欄必填，將視為物流收件人信箱 <br>若有開啟電子發票功能且CarrierType=amego時，此欄位必填|
| ProdDesc | Y | string | 商品說明 | 長度限制: 550，若超出則系統將自動截斷移除<br> 格式: 可透過半形分號(;)帶入多個敘述 |
| CreditHash | C | string | 信用卡 Hash | 首次信用卡Token交易回傳的 CreditHash 值|
| API3D | C | int | 幕後強制3D | 1=強制3D<br> |
| EnName | C | string | 啟用信用卡3D交易時需輸入持卡人英文名稱，供發卡行驗證 | 格式: [ A-Za-z,-.空白] |
| ReturnURL | C | string | 返回指定網址<br>僅於API3D=1時使用,於3D頁面完成後導回指定網址 | 格式: 完整網址 |
| UserIP | C | string | 消費者IP<br>若有帶入則會列入全平台風險管控機制，協助阻擋異常交易 | 格式: 支援IPv4 和 IPv6 格式 |
| BuyerHash | C | string | 買方會員Token Hash | 帶入買方 Token Hash 可完成買方驗證及交易綁定於此買方會員<br>若商店啟用開放交易金額上限，且交易金額大於訂單金額限制時，此欄位為必填<br>買方 Token Hash取得方式：請先使用 [整合式支付頁 UNiPaypage (UPP)](https://docs.payuni.com.tw/web/#/7/34 "整合式支付頁 UNiPaypage (UPP)")帶入BuyerToken參數，消費者完成買方註冊或登入且交易完成後取得 |
| CarrierType | Y,C | string | 發票載具類別 | 如需開立發票此參數必帶，無須開立則不用帶此參數。<br>3J0002 = 手機條碼<br>CQ0001 = 自然人憑證<br>amego = 會員載具<br>Donate = 捐贈碼<br>Company = 公司發票<br> |
| CarrierInfo | Y,C | string | 載具內容 | 當 CarrierType 為3J0002、CQ0001、Donate、Company 時,此欄必需填入對應資訊。<br>例如：CarrierType=3J0002時，CarrierInfo需填手機條碼(含/)<br>CarrierType=CQ0001時，CarrierInfo需填自然人憑證<br>CarrierType=Donate時，CarrierInfo需填捐贈碼<br>CarrierType=Company時，CarrierInfo需填統編<br>CarrierType=amego時，此欄位免填 |
| InvBuyerName | Y,C | string | 買方名稱或買方公司抬頭 | 當 CarrierType 有帶參數時，此欄位必填。<br>不可填0、00、 000及0000 |

若有開啟優惠劵功能時，使用優惠碼於幕後API
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| PromoCode | Y | string | 優惠碼 |  |
| DiscountAmt | Y | int | 折扣金額 |  |
| OrderAmt | Y | int | 原訂單金額 |  |
| CouponNotifyURL | C | string | 優惠劵發劵背景通知網址 | 　|


若有開啟物流功能時，使用信用卡幕後API做純門市取貨/純送貨到宅(即取貨不付款)
則需傳遞以下參數：

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| ServiceType | Y | string | 取件方式 | 固定為3=取貨不付款 |
| Consignee | Y | string | 取件人姓名 | 限制長度：10<br>中文5個字，英文10個字 (請填寫真實姓名，超商取件時核對身分使用) |
| ConsigneeMobile | Y | string | 取件人手機號碼 | 限填手機號碼09開頭，半形數字(請填寫真實手機號碼，包裹到店通知與超商取件時核對身分使用)|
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
| Status | 狀態代碼 | SUCCESS=成功<br/>UNKNOWN=等待授權結果逾期<br/>UNAPPROVED=訂單待確認，買家會員資格審查中<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.2 |
| EncryptInfo | 加密字串 | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|
| HashInfo | 加密 Hash | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>UNKNOWN=等待授權結果逾期<br>UNAPPROVED=訂單待確認，買家會員資格審查中<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")|
| Message | 狀態說明 | 授權成功=信用卡授權成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")<br/>UNKNOWN=系統忙碌中，尚未確認交易結果<br>當60秒無收到銀行回應會先回覆UNKNOWN，後續若有取得交易結果會Notify至NotifyURL，或建議可於15分鐘後發動交易查詢確認交易狀態|
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] 　　|
| Gateway | 交易標記 | 1=幕後  |
| TradeNo | UNi序號 | 　　|
| TradeAmt | 訂單金額 | 　　|
| TradeStatus | 訂單狀態 | 1=已付款<br>2=付款失敗<br>3=付款取消<br>8=訂單待確認|
| PaymentType | 支付工具 | 1=信用卡 |
| CardBank | 發卡銀行(代碼) | 若為國內發卡行則為銀行代碼(3碼)，若非國內發卡行則為"-" |
| Card6No | 卡號前六碼 | 　　|
| Card4No | 卡號後四碼 | 　　|
| CardInst | 分期數 | 　　|
| FirstAmt | 首期金額 | 　　|
| EachAmt | 每期金額 | 　　|
| ResCode | 回應碼 | 　　|
| ResCodeMsg | 回應碼敘述 | 　　|
| AuthCode | 授權碼 | 　　|
| AuthBank | 授權銀行(代碼) | 　　|
| AuthBankName | 授權銀行(名稱) | 　　|
| AuthType | 授權類型 | 1=一次<br>2=分期<br>7=銀聯 |
| AuthDay | 授權日期 | 格式: YYYYMMDD |
| AuthTime | 授權時間 | 格式: HHIISS |
| CreditHash | 信用卡Token Hash | Token專用返回參數 <br>有 CreditToken 且授權成功才會壓碼 |
| CreditLife | 信用卡Token 有效日期 | 格式: MMYY |
| CoBrandCode | 聯名卡代號 | 聯名卡交易識別代號(需事先設定) |

| 強制3D<br>(API3D=1) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=建立幕後3D成功<br> 若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")|
| Message | 狀態說明 | 建立幕後3D成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")|
| URL | 強制3D導頁網址 | 　　|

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

