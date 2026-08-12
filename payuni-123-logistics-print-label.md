<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/123
> 版本：Ver 1.0 ｜ 擷取日期：2026-08-12

# <font color=5c3A93>超商出貨單列印(前景)</font>

##### 簡要描述

- 當使用物流工具出貨時，需列印出貨單貼至包裹。
- 使用前登入PAYUNi後台，開通物流服務功能並向PAYUNi提出申請開啟【物流幕後API服務】與設定IP，等候審核通過後，即可開始使用物流幕後API

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的物流工具。
- 物流工具：7-ELEVEN超商常溫/冷凍取貨
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`
-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/logistics/print_label`
- 正式區：` https://api.payuni.com.tw/api/logistics/print_label`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
-  Form Post

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。


##### 請求參數
- Y=必要；C=選填


| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Version | Y | String | 版本 | 固定 1.0 |
| EncryptInfo | Y | String| AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | String| SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo)  | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Timestamp | Y | Int | 時間戳記 | 格式：time() |
| ShipTradeNo | Y | String | UNi物流序號 | 最多限制50筆，須以「半形逗號」隔開 |
| GoodsType | Y | Int | 寄件型態 |1=常溫，2=冷凍 |
| LgsType | Y | String | 物流型態 |B2C=大宗寄倉<br>C2C=店到店 |
| ShipType | Y | Int | 通路類別 |1=7-ELEVEN |
| ShipDate | Y | String | 出貨日期 | 格式為 YYYYMMDD<br>B2C出貨不得為當日 |
| LabelMode | C | Int | 列印標籤格式 |1=A4版型<br>2=直立式 <br>沒帶此值預設列印LabelMode=1|

備註：
1)資料回傳亦採用 Form Post 方式回傳
2)C2C模式：列印出貨單需由PAYUNi系統跳轉至超商進行列印，商店不得自行連線取得，否則將導致連線失敗。
3)B2C模式：由PAYUNi系統直接顯示出貨單供列印。

##### Notify回傳參數

若送建立超商物流單請求時，其中有填寫NotifyURL參數，則該物流單發動列印成功時，會收到此Notify通知列印結果。

| 參數  | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status | String | 狀態 | SUCCESS=成功<br>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")|
| Message | Int | 狀態說明 |  |
| MerID | String | 商店代號 |  |
| ShipTradeNo | String | UNi物流序號 | |
| GoodsType | Int | 寄件型態 |1=常溫，2=冷凍 |
| LgsType | String | 物流類型 | B2C=大宗寄倉<br>C2C=店到店 |
| ShipType | Int | 通路類別 | 1=7-ELEVEN |
| PartnerId | String | 母代碼 | 3碼 |
| Odno | String | 出貨單編號 |8碼 |
| ValidationNo | String | 驗證碼 |4碼<br>店到店專用 |
| ApiType | String | API類別 |固定回傳 Print |

備註：
1) B2C大宗寄倉7-11配編編號查詢：PartnerId(3碼)+Odno(8碼)=11碼
2) C2C店到店7-11配編編號查詢：Odno(8碼)+ValidationNo(4碼)=12碼
3) LabelMode用於判斷B2C與C2C列印標籤格式；C2C店到店列印時，系統將跳轉至7-11超商列印網址
