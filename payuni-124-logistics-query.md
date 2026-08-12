<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/124
> 版本：Ver 1.1 ｜ 擷取日期：2026-08-12

# <font color=5c3A93>物流單查詢</font>

##### 簡要描述

- 供查詢物流狀態，包含：7-ELEVEN超商、黑貓宅配寄取貨(常溫、冷凍、冷藏)
- 透過7-ELEVEN配送物流單可於數網查件網站查詢配送編號的貨態：https://tracking.shopmore.com.tw/
- 透過黑貓宅配配送物流單可於黑貓宅配包裹查詢頁面查看配送編號的貨態：https://www.t-cat.com.tw/inquire/trace.aspx

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的物流工具。
- 物流工具：7-ELEVEN超商常溫/冷凍取貨、黑貓宅配常溫/低溫取貨
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------

##### 物流查詢流程
<img src="">


-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/logistics/query`
- 正式區：` https://api.payuni.com.tw/api/logistics/query`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。
- ※請注意此查詢API需升至1.1版。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。


##### 請求参数
- Y=必要；C=選填


| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Version | Y | String | 版本 | 固定 1.1 |
| EncryptInfo | Y | String | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | String | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |


| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Timestamp | Y | Int | 時間戳記 | 格式：time() |
| LgsType | Y | String | 物流型態 | B2C=超商大宗寄倉<br>C2C=超商店到店<br>HOME=黑貓宅配<br>C2B=超商退貨便 |
| ShipTradeNo | C | String | UNi物流序號 | 物流型態代入B2C/C2C/HOME時需填寫 |
| TradeType | C | Int | 宅配類別 | (僅限宅配查詢使用)<br>1=正物流<br>2=逆物流<br>LgsType帶HOME而此參數未帶值時，將直接帶入預設值1=正物流 |
| ReturnOdno | C | String | 退貨便編號 | 物流型態代入C2B時需填寫<br>提供12碼退貨便編號<br>(8碼退貨便單號+4碼驗證碼) |


- 備註：ShipTradeNo 與 ReturnOdno 參數需二擇一填寫


##### 返回參數

| 參數 | 類型 | 說明 | 備註 |
| --- | --- | --- | --- |
| Status | String | 狀態 | SUCCESS=成功<br>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼") |
| MerID | String | 商店代號 | 　　 |
| Version | String | 版本 | 固定 1.1 |
| EncryptInfo | String | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | String | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

- 請求時選擇帶ShipTradeNo條件的回傳

| 參數<br>(EncryptInfo) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status | String | 狀態 | SUCCESS=成功<br>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")　　|
| Message | String | 狀態說明 | 顯示原因 |
| MerID  | String | 商店代號 | 　　|
| PartnerId  | String | 母代碼 | (若是黑貓宅配則固定回CAT) |
| MerTradeNo | String | 自訂編號  | 限制長度：25<br>格式: [A-Za-z0-9_-]<br>10分鐘內不可重複<br> |
| TradeNo  | String | UNi序號 | 　　|
| ShipTradeNo | String | UNi物流序號 |　|
| Odno | String | 出貨單編號/宅配託運單號 | 超商出貨單編號均為8碼<br>宅配託運單號為12碼 |
| GoodsType  | Int | 寄件型態  | 1=常溫，2=冷凍，3=冷藏  |
| LgsType  | String | 物流型態  | B2C=大宗寄倉<br>C2C=店到店<br>HOME=黑貓宅配 |
| ShipType  | Int | 通路類別  | 1=7-ELEVEN, 2=黑貓宅配 |
| ServiceType  | Int | 取件方式  | 1=取貨付款，3=取貨不付款 |
| ShipAmt  | Int | 取貨付款金額  | 代收金額 |
| Consignee | String | 收件人 | 隱碼顯示，例如：周*宇 |
| ConsigneeMobile  | String | 收件人手機號碼 | 隱碼顯示<br>例如：09＊＊＊＊＊123 |
| ShipStatus | Int | 物流貨態狀態碼 |  [詳閱物流貨態狀態碼](https://docs.payuni.com.tw/web/#/7/120 "詳閱物流貨態狀態碼")|
| PickupStoreType  | Int |取貨門市類型  |物流貨態狀態碼81-門市關轉，會提供此參數區分關轉門市類型  1=取件門市 ，2=退件門市  |
| ShipStatusDesc  | String | 貨態說明 |  |
| ShipStatusTime  | Datetime | 貨態日期 | 顯示最新貨態的更新日期時間<br>格式: YYYY-MM-DD HH:II:SS |


| 大宗寄倉<br>(LgsType=B2C) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| StoreID | String | 取件門市代碼  |  |
| StoreName | String | 取件門市名稱  | <br> |

| 店到店<br>(LgsType=C2C) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| ValidationNo | String | 驗證碼 | 驗證碼為4碼 |
| StoreID | String | 取件門市代碼  |  |
| StoreName | String | 取件門市名稱  | <br> |


| 黑貓宅配<br>(LgsType=HOME) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| FileNo | String | 檔名序號  | 用以重新下載託運單PDF檔<br>(FileNo的有效期限為取號後24小時內) |
| TradeType | Int | 宅配類別 | 1=正物流<br>2=逆物流 |
| ConsigneeAddress  | String | 收件人地址 | <br> |


- 請求時選擇帶ReturnOdno條件的回傳

| 參數<br>(EncryptInfo) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status | String | 狀態 | SUCCESS=成功<br>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")　　　|
| Message | String | 狀態說明 | 顯示原因 |
| MerID  | String | 商店代號 | 　　|
| PartnerId | String | 母代碼 |3碼 |
| RefundODNO  | String | 退貨便編號 | 8碼|
| ValidationNo | String | 退貨便驗證碼 | 4碼 |
| LgsType  | String | 物流型態  | C2B=退貨便<br>退貨便不支援店到店服務 |
| ShipType  | Int | 通路類別  | 1=7-ELEVEN |
| ServiceType  | Int | 退貨付款方式  | 4=退貨付款，5=退貨不付款 |
| TradeAmt  | Int | 訂單價值金額  |  |
| ShipAmt  | Int | 退貨付款金額  | 代收金額 |
| DeadlineDate | Date | 繳費期限  |格式：YYYY-MM-DD HH:II:SS  |
| ShipStatus | Int | 物流貨態狀態碼 | [詳閱物流貨態狀態碼](https://docs.payuni.com.tw/web/#/7/120 "詳閱物流貨態狀態碼")|
| ShipStatusDesc  | String | 貨態說明 |  |
| ShipStatusTime  | Datetime | 貨態日期 | 顯示最新貨態的更新日期時間<br>格式: YYYY-MM-DD HH:II:SS |

- 備註：
(1) 7-ELEVEN B2C大宗寄倉出貨編號查詢：PartnerId(3碼)+Odno(8碼)=11碼
(2) 7-ELEVEN C2C店到店出貨編號查詢：Odno(8碼)+ValidationNo(4碼)=12碼
(3) 7-ELEVEN C2B退貨便退貨編號查詢：RefundODNO(8碼)+ValidationNo(4碼)=12碼
[超商物流貨態查詢系統](https://tracking.shopmore.com.tw/ "超商物流貨態查詢系統")
