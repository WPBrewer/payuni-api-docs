<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/103
> 版本：Ver 1.1 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>超商門市地圖(前景)</font>

##### 簡要描述

- 當使用物流工具為超商取貨時，消費者需用特定的超商門市地圖API選擇取貨門市。
- 請留意：各項物流工具寄件類型(冷凍、常溫)的門市地圖略有不同。
- 超商門市地圖(前景)API版本號1.1為增加 限本島/含離島 以及MobileTag參數。(若版本號為1.0則無此選擇)

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的物流工具。
- 物流工具：7-ELEVEN超商常溫/冷凍取貨(大宗寄倉B2C)
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`
-------------------------------------------


##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/logistics/ship_map`
- 正式區：` https://api.payuni.com.tw/api/logistics/ship_map`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。



##### 請求方式
-  Form Post

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 請求參數
- 各API統一規格：商店→系統
- Y=必要；C=選填


| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | String | 商店代號 | 　　|
| Version | Y | String | 版本 | 固定 1.1 |
| EncryptInfo | Y | String | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | String | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |


| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Timestamp | Y | Int | 時間戳記 | 格式：time() |
| MerKeyNo | Y | String | 自訂編號  | 限制長度：20<br>商店能辨識使用即可<br>提醒：Tag=4或5時，請帶UNi物流序號 |
| GoodsType | Y | Int | 寄件型態 |1=常溫，2=冷凍 |
| LgsType | Y | String | 物流型態 |B2C=大宗寄倉<br>C2C=店到店 |
| ShipType | Y |Int | 通路類別 |1=7-ELEVEN |
| MapType | Y | Int | 地圖涵蓋區域 |1=僅限本島<br>2=本島含離島<br>GoodsType=2，則MapType固定為2 |
| MapReturnURL | C | String | 接收物流門市資訊 |可為空值<br>該參數有值時：Tag = 2、3、4、5，會以前景方式，將頁面導回指定URL。 |
| Tag | Y | Int | 標記 |2=回傳選取的門市資訊<br>3=更新商店的退貨門市(僅限C2C使用)<br>4=更新物流單的取件門市<br>5=更新指定一筆物流單的<br>退貨門市(僅限C2C使用) |
| MobileTag | C | String | 標記 |N=PC版<br>Y=手機版<br>若沒帶此參數，則一律顯示PC版門市地圖 |

備註：
1.)若買家選擇的取件門市因天災、門市調整、連假等原因暫停取件服務，物流中心會發送【門市關轉】貨態。PAYUNi收到上述貨態後會寄送門市關轉通知信，提醒廠商變更門市。
2.)請在收到上述貨態規定期限內進行變更門市，傳遞方式如：傳遞LgsType=B2C、Tag=4更新物流單的取件門市。
3.)大宗寄倉(B2C)更換門市期限為：收到門市關轉通知(D)+2天 23:59 前要進行更換。
4.)店到店(C2C)更換門市期限為：收到門市關轉通知那天(D)+6天 23:59前要進行更換。
5.)店到店(C2C)若要重選門市時，請留意Tag的參數用法：Tag=3為商店的C2C退貨門市重選；Tag=5為指定一筆C2C物流單的退貨門市重選; Tag=4為C2C取件門市重選。
6.)若寄件型態為冷凍，則超商取貨門市一律依據超商可選門市規定：GoodsType=2，MapType=2。


##### MapReturnURL有指定位址時返回之參數
- 各API統一規格：系統→商店


| 參數 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status | String | 狀態代碼 | SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼") |
| MerID | String | 商店代號 | 　　|
| Version | String | 版本 | 固定 1.1 |
| EncryptInfo | String | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | String | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |


| 參數<br>(EncryptInfo) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| Status |String | 狀態 | SUCCESS=成功<br>失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")　　|
| Message | String | 狀態說明 | 顯示原因 |
| MerID | String | 商店代號 | 　　|
| MerKeyNo | String | 自訂編號  |商店能辨識使用即可<br>提醒：Tag=4或5時，請帶UNi物流序號  |
| GoodsType | Int | 寄件型態  | 1=常溫，2=冷凍 |
| LgsType | String | 物流型態  | B2C=大宗寄倉<br>C2C=店到店 |
| ShipType | Int | 通路類別  | 1=7-ELEVEN |
| MapJson  | String | 物流門市資訊  | JSON格式 |


| 參數<br>(MapJson) | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- |
| StoreType | String | 7-ELEVEN | 　　|
| StoreID | String | 門市代碼 | 限制長度：6，例如：916712 |
| StoreName| String | 門市名稱 |限制長度：12，例如：敦安門市|
| Address | String | 門市地址 |例如：台北市大安區安和路一段2<br>7號  |
| InsularArea | String |門市區域識別代碼  | I=本島<br>O=離島 |
