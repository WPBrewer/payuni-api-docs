<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/333
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19





# <font color=5c3A93>交易取消超商代碼(CVS)</font>

##### 簡要描述

- 已完成超商代碼取號，但尚未使用多媒體事務機列印繳費單，則可透過此功能發動取消代號訊息。
- 若在商店發動取消代號前，消費者已經完成使用多媒體事務機列印繳費單，則該筆代碼仍可繳費成功。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------

##### 交易取消超商代碼流程
<img src="https://i.imgur.com/Q6MbU5B.jpeg">

-------------------------------------------

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/cancel_cvs`
- 正式區：`https://api.payuni.com.tw/api/cancel_cvs`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 測試區超商代碼繳費付款完成測試
- 如欲測試付款完成結果，可登入測試區於交易動態明細點選「模擬繳費」按鈕。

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
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| PayNo | Y | string | 超商代碼 | 8碼或12碼的長度　 |

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/334 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |


| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=取消超商代碼成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/334 "錯誤代碼") |
| Message | 狀態說明 | SUCCESS=取消超商代碼成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/334 "錯誤代碼")　|
| MerID | 商店代號 | 　　|
| TradeAmt | 訂單金額 | 　　|
| PayNo | 超商代碼 | 取消成功會回8碼　　|
| VerifyCode | 驗證碼 | 取消成功會回4碼　　|
| PaymentType | 支付方式 | 固定3　　|

取消成功的EncryptInfo解密範例：
Status=SUCCESS&Message=%E5%8F%96%E6%B6%88%E8%B6%85%E5%95%86%E4%BB%A3%E7%A2%BC%E6%88%90%E5%8A%9F&MerID=U01514169&TradeAmt=3655&PayNo=25124481&VerifyCode=2326&PaymentType=3
