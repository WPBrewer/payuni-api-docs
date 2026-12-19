<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/291
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>超商物流貨態通知  NOTIFY</font>

##### 簡要描述

若商店於PAYUNi後臺有開通超商物流服務時，有設定貨態Notify URL，則包裹交寄有可透過此Notify機制，接收包裹貨態更新的資訊，便利管理包裹配送狀況。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，申請開通所需要的超商物流服務(大宗寄倉、店到店的常溫或冷凍配送)
- 於PAYUNi平台 > 物流設定 > 申請/查看物流頁面輸入貨態Notify URL
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

##### Notify參考格式 : 貨態通知  PAYUNi→Merchant
大宗寄倉(B2C)與店到店(C2C)貨態通知時，回傳參數如下(EncryptInfo解密參數)：


| 參數 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status | String | 狀態 | SUCCESS=成功<br>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")　　|
| Message | String | 狀態說明 | 貨態狀態處理成功({ShipStatus }) |
| MerID  | String | 商店代號 | 　　|
| PartnerId  | String | 母代碼 |3碼 　　|
| ShipTradeNo  | String | UNi物流序號 | 　　|
| LgsType  | String | 物流型態  | B2C=大宗寄倉<br>C2C=店到店 |
| GoodsType  | Int | 寄件型態  | 1=常溫，2=冷凍  |
| ShipType  | Int | 通路類別  | 1=SEVEN |
| Odno  | String | 出貨單編號  |超商出貨單編號均為8碼，若要透過交貨便查詢系統，B2C為11碼、C2C為12碼  |
| ShipStatus | Int | 物流貨態狀態碼 |  [詳閱物流貨態狀態碼](https://docs.payuni.com.tw/web/#/7/120 "詳閱物流貨態狀態碼")|
| PickupStoreType  | Int |取貨門市類型  |物流貨態狀態碼81-門市關轉，會提供此參數區分關轉門市類型  1=取件門市 ，2=退件門市  僅在狀態碼為 81 時回傳，其他貨態不會包含此參數  |
| ShipStatusDesc  | String | 貨態說明 |  |
| ShipStatusTime  | DateTime | 貨態日期 | 顯示最新貨態的更新日期時間<br>格式: YYYY-MM-DD HH:II:SS |
| ApiType  | String | API類別 | 固定回傳 ShipStatus |


退貨便(C2B)貨態通知時，回傳參數如下(EncryptInfo解密參數)：

| 參數 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status | String | 狀態 | SUCCESS=成功<br>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")　　|
| Message | String | 狀態說明 | 貨態狀態處理成功({ShipStatus }) |
| MerID  | String | 商店代號 | 　　|
| PartnerId  | String | 母代碼 |3碼 　　|
| RefundODNO  | String | 退貨便編號 |8碼 　　|
| ValidationNo  | String | 退貨便驗證碼 |4碼 　　|
| LgsType  | String | 物流型態  | C2B=退貨便 |
| GoodsType  | Int | 寄件型態  | 1=常溫 |
| ShipType  | Int | 通路類別  | 1=SEVEN |
| ShipStatus | Int | 物流貨態狀態碼 |  [詳閱物流貨態狀態碼](https://docs.payuni.com.tw/web/#/7/120 "詳閱物流貨態狀態碼")|
| ShipStatusDesc  | String | 貨態說明 |  |
| ShipStatusTime  | DateTime | 貨態日期 | 顯示最新貨態的更新日期時間<br>格式: YYYY-MM-DD HH:II:SS |
| ApiType  | String | API類別 | 固定回傳 ShipStatus |
