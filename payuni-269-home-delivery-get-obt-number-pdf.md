<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/269
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>產宅配編號並下載託運單PDF檔(前景)</font>

##### 簡要描述

- 當使用黑貓宅配出貨時，需列印託運單貼至包裹。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的物流工具。
- 物流工具：黑貓宅配(含正物流常溫與低溫配送)
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`
-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/home_delivery/get_obt_number_pdf`
- 正式區：` https://api.payuni.com.tw/api/home_delivery/get_obt_number_pdf`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
-  Form Post

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。


##### 請求参数
- Y=必要；C=選填


| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Version | Y | String | 版本 | 固定 1.0 |
| EncryptInfo | Y | String | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | String | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列")|

| 參數<br>(EncryptInfo)  | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Timestamp | Y | Int | 時間戳記 | 格式：time() |
| PostType | C | Int | 傳遞方式 | 1=前景 |
| PrintType | C | Int | 列印模式 | 固定且預設=1 |
| ShipTradeNo | Y | String | UNi物流序號 | 填入多筆時須以「半形逗號」隔開 |
| GoodsType | Y | Int | 寄件型態 | 1=常溫，2=冷凍，3=冷藏 |
| LgsType | Y | String | 物流型態 | 固定為HOME |
| ShipType | Y | Int | 通路類別 | 2=黑貓 |
| ShipDate | Y | Date | 出貨日期 | 格式為 YYYYMMDD，<br>必須大於今日，且不得為周日及其他國定假日 |
| DeliveryDate | Y | Date | 希望配達日期 | 格式為 YYYYMMDD，<br>必須大於出貨日期，且不得為周日及其他國定假日 |
| Spec | Y | Int | 規格代碼 | 1=60，<br>2=90，<br>3=120，<br>4=150 (冷凍、冷藏不支援此規格) |
| HideProdDesc | C | String | 是否隱藏商品名稱 | 預設N=無須隱藏，<br>Y=要隱藏 |
| Memo | C | String | 給黑貓的話 | 最長100位<br>每個英文字母長度算一位，每個中文字或全形字符均算兩位 |


- 備註：會產出託運單PDF檔供下載。
