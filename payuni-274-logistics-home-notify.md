<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/274
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>宅配貨態通知</font>

- 請於開通黑貓宅配時，填寫貨態Notify URL。
- 交寄包裹貨態更新時會發送Notify通知。

##### 返回參數

| 參數 | 類型| 說明 | 備註 |
| --- | --- | --- | --- |
| Status | String | 狀態代碼 |  SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼") |
| MerID | String | 商店代號 | 　　 |
| Version | String | 版本 | 固定 1.0 |
| EncryptInfo | String | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |
| HashInfo | String | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |


| 參數 (EncryptInfo) | 類型 | 說明 | 備註 |
| --- | --- | --- | --- |
| Status | String | 狀態代碼 |  SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/119 "錯誤代碼")  |
| Message | String | 狀態訊息 |  |
| MerID | String | 商店代號 |  |
| TradeType | Int | 宅配類別 | 1=正物流(黑貓宅配)，<br/>2=逆物流(黑貓退貨) |
| ShipTradeNo | String | UNi物流序號 |  |
| OBTNumber | String | 宅配單號 |  |
| GoodsType | Int | 寄件型態 | 1=常溫，2=冷凍，3=冷藏 |
| LgsType | String | 物流型態 | 固定為HOME |
| ShipType | Int | 通路類別 | 2=黑貓 |
| FileNo | String | 檔名序號 | 用以重新下載託運單PDF檔 |
| ShipStatus | Int | 貨態代碼 | 請參考 [貨態代碼](https://docs.payuni.com.tw/web/#/23/218 "貨態代碼") |
| ShipStatusDesc | String | 貨態說明 |  |
| ShipStatusTime | Date | 貨態處理時間 |  |
| ApiType | String | API類別 | 固定回傳 ShipStatus |

- 備註：FileNo的有效期限為取號後24小時內，請務必於此序號過期前下載託運單PDF檔
