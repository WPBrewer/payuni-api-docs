<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/391
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>優惠券使用查詢</font>

##### 簡要描述

- 提供會員查詢優惠券是否可使用

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

-------------------------------------------


##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/coupon/chk_use`
- 正式區：` https://api.payuni.com.tw/api/coupon/chk_use`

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
| MerTradeNo | Y | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] <br> <font color=red> 與 TradeNo 擇一</font> |
| TradeAmt | Y | int | 訂單金額 |  |
| PromoCode | Y | string | 優惠碼 | 　|
| Timestamp | Y | int | 時間戳記 | 　　|


##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/docs/web/#/7/393 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=查詢成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/docs/web/#/7/393 "錯誤代碼") |
| Message | 狀態說明 | 查詢成功<br> 若失敗請參考  [錯誤代碼](https://docs.payuni.com.tw/docs/web/#/7/393 "錯誤代碼") |
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] |
| TradeAmt | 訂單金額 | 　　|
| PromoCode | 優惠碼 |  |
| CouponName | 優惠劵名稱 |  |
| CouponType | 優惠劵類型  | 1=折扣券<br>2=現金券 |
| Discount | 折扣金額/%數 |  |
| CampaignName | 活動名稱 |  |
| CampaignNo | 活動序號 |  |
| CouponNo | 優惠劵序號 |  ||
