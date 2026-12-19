<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/39
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>交易取消授權(CREDIT)</font>

##### 簡要描述

- 信用卡交易取消授權，信用卡已完成授權的交易，尚未執行請款可透過此功能向銀行發動取消授權訊息
- 包含以下：
- 信用卡一次付清
- 分期付款
- 國外卡
- 已授權之信用卡交易，但尚未請款，若有取消訂單發生可自行發動取消授權。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------

##### 信用卡取消授權交易流程
<img src="https://i.imgur.com/VzVdmrK.png">

-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/trade/cancel`
- 正式區：` https://api.payuni.com.tw/api/trade/cancel`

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
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| TradeNo | Y | string | UNi序號 | 　 |
| Timestamp | Y | int | 時間戳記 | 格式: time() |

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/42 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | AES加密字串 | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | SHA256加密字串 | 請參考[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/42 "錯誤代碼") |
| Message | 狀態說明 | 取消授權成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/42 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| TradeNo | UNi序號 | 　　|
