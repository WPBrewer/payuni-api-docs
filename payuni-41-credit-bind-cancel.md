<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/41
> 版本：Ver 1.0 ｜ 擷取日期：2026-08-12

# <font color=5c3A93>信用卡Token取消(約定/記憶卡號)(CREDIT)</font>

##### 簡要描述

- 取消於平台綁定之信用卡Token (約定/記憶卡號)

-------------------------------------------

##### 取消綁定之信用卡Token流程

<img src="https://i.imgur.com/cPGCNYR.png">

-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/credit_bind/cancel`
- 正式區：` https://api.payuni.com.tw/api/credit_bind/cancel`

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 請求参数
- Y=必要；C=選填

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| UseTokenType | Y | int | 信用卡 Token 類型 | 1=綁定<br>2=記憶卡號 |
| BindVal | Y | string | 信用卡 Token 或 <br> 信用卡 Hash | 1. 當 UseTokenType 為綁定時，請帶 CreditHash 進行取消。<br><br> 2. 當 UseTokenType 為記憶卡號時，請帶 CreditToken 進行取消。　|
| CreditTokenType | C | int | 信用卡 Token 紀錄類型 | 1=會員(預設)<br>2=商店 |
| Timestamp | Y | int | 時間戳記 | 格式: time() |

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/49 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/49 "錯誤代碼") |
| Message | 狀態說明 | 取消成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/49 "錯誤代碼") |

