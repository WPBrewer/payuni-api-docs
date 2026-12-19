<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/390
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>優惠券發放通知</font>

- 當該商店交易有符合發劵設定且為自行發放並設定notfiy

將回傳以下參數：

##### 返回參數

| 參數 | 說明 | 備註 |
| --- | --- | --- |
| Status | 狀態代碼 | 請參考錯誤代碼<br>[ATM轉帳](https://docs.payuni.com.tw/web/#/7/46)<br>[超商代碼](https://docs.payuni.com.tw/web/#/7/47)<br>[愛金卡 icash Pay](https://docs.payuni.com.tw/web/#/7/70) |
| MerID | 商店代號 | 　　 |
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29) |


| 參數 (EncryptInfo) | 說明 | 備註 |
| --- | --- | --- |
| Status | 狀態代碼 | 請參照錯誤代碼連結 |
| Message | 狀態訊息 | 請參照錯誤代碼連結 |
| MerID | 商店代號 |  |
| TradeNo | UNi序號 |  |
| MerTradeNo | 商店訂單編號 |  |
| CouponList | array |  ||

| 參數 (CouponList) | 說明 | 備註 |
| --- | --- | --- |
| PromoCode | 優惠碼 |  |
| CampaignName | 活動名稱 |  |
| CampaignNo | 活動序號 |  |
| CouponName | 優惠劵名稱 |  |
| CouponNo | 優惠劵序號 |  |
| CouponURL | 優惠劵網址 |  | |

