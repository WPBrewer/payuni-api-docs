<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/53
> 版本：Ver 1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>一頁收款 UNiOnepage (UOP)  NOTIFY</font>

##### 簡要描述

- PAYUNi平台提供金流代收服務並整合所有支付方式，會員可透過平台以最快速的串接方式，滿足消費者各種支付方式的需求。

- 本文件主要說明整合式支付串接方式，與各種支付交易流程，支付頁面採RWD設計，能讓消費者在不同設備的瀏覽器上，呈現最佳的瀏覽支付頁面，提供消費者多元的支付選擇。

##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>
  於PAYUNi平台>新增一頁收款 > 通知設定 (輸入可通知Notify網址)
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | 請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/30 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | 請參照錯誤代碼連結 |
| Message | 狀態訊息 | 請參照錯誤代碼連結 |
| MerchantId | 商店代號 |  |
| MerchantName | 商店名稱 |  |
| CreateTime | 建立時間 |  |
| No | UNI序號 |  |
| OrderNo | 商店訂單編號 |  |
| TradeAmt | 訂單金額 |  |
| PayType | 支付種類 |  |
| PayName | 支付名稱 |  |
| PaymentType | 支付工具 | 1=信用卡<br>2=ATM轉帳<br>3=代碼<br>5=取貨付款<br>6=愛金卡 (ICash)<br>7=後支付 (Aftee)<br>10=宅配到付<br>11=街口支付 |
| TradeStatus | 訂單狀態 | 0=等待付款<br>1=付款完成<br>2=付款失敗<br>3=付款取消<br>4=交易逾期<br>5=退款完成<br>6=取號失敗<br>8=訂單待確認<br>9=尚未付款|
| LinkName | 連結名稱 | 　　|
| LinkCategory | 連結類別 | 交易,繳費,捐款 　　|
| LinkType | 連結種類 | 1=單次<br>2=重複 　　|
| ResultMsg | 回應狀態結果 | 　　|
| Invoice | 是否索取收據,發票 | 　　|
| Taxid | 開立統編| 　　|
| PaymentName | 付款人名稱| 　　|
| PaymentIdentity | 付款人身分證編號| 　　|
| PaymentPhone | 付款人聯絡電話| 　　|
| PaymentEmail | 付款人電子信箱| 　　|
| ReceiptName | 收貨人名稱| 　　|
| ReceiptPhone | 收貨人電話| 　　|
| DomicileAddr | 戶籍地址| 　　|
| ContactAddr | 聯絡地址| 　　|
| ReceiptAddr | 收據地址| 　　|
| RemarkInfo | 備註| 連結種類:交易或繳費 顯示買家備註內容 　　|

| 信用卡<br>(PaymentType=1) | 說明 | 備註 |
| ----- | ----- | ----- |
| Card6No | 卡號前六碼 | 　　|
| Card4No | 卡號後四碼 | 　　|
| CardInst | 分期數 | 　　|
| FirstAmt | 首期金額 | 　　|
| EachAmt | 每期金額 | 　　|
| ResCode | 回應碼 | 　　|
| ResCodeMsg | 回應碼敘述 | 　　|
| AuthCode | 授權碼 | 　　|
| AuthBank | 授權銀行(代碼) | 　　|
| AuthBankName | 授權銀行(名稱) | 　　|
| AuthType | 授權類型 | 1=一次<br>2=分期<br>3=紅利<br>4=Apple Pay<br>7=銀聯<br>8=Click to Pay |
| AuthDay | 授權日期 | 格式: YYYYMMDD |
| AuthTime | 授權時間 | 格式: HHIISS |

| 虛擬帳號<br>(PaymentType=2) | 說明 | 備註 |
| ----- | ----- | ----- |
| BankType | 銀行(代碼) | 請參考 [銀行代碼(數字)](https://docs.payuni.com.tw/web/#/7/50 "銀行代碼(數字)") |
| BankName | 銀行名稱 | 　　|
| PayNo | 繳費虛擬帳號 | 　　|
| PaySet | 繳費設定 | 1=一次性<br>2=重覆性 |
| ExpireDate | 繳費截止時間 | 格式: YYYY-MM-DD HH:II:SS |

| 超商代碼<br>(PaymentType=3) | 說明 | 備註 |
| ----- | ----- | ----- |
| Store | 超商(代碼) | 請參考 [超商代碼(英文)](https://docs.payuni.com.tw/web/#/7/51 "超商代碼(英文)") |
| PayNo | 繳費代碼 | 　　|
| ExpireDate | 繳費截止時間 | 格式: YYYY-MM-DD HH:II:SS |

| 超商物流 <br>(PaymentType=5)  | 說明 | 備註 |
| ----- | ----- | ----- |
| ShipTradeNo | UNi物流序號  | 　　|
| GoodsType | 寄件型態  |1=常溫<br>2=冷凍)|
| LgsType | 物流運送模式  | 1=B2C(大宗寄倉)|
| ShipType | 物流運送通路 超商/貨運通路別 |1=7-ELEVEN |
| ServiceType | 取貨方式  |1=取貨付款 <br> 3=取貨不付款 |
| StoreName | 取貨門市 | 　　|
| StoreAddr | 取貨地址 | 　　|
| Consignee | 取貨人姓名 | 　　|
| ConsigneeMobile | 取貨人手機 | 　　|

| icash Pay<br>(PaymentType=6) | 說明 | 備註 |
| ----- | ----- | ----- |
| ICPNo | 愛金卡交易序號  |
| ICPPayDT | 付款日期時間 | 格式: YYYY-MM-DD HH:II:SS  　　|

| 後支付 (Aftee)<br>(PaymentType=7) | 說明 | 備註 |
| ----- | ----- | ----- |
| ICPNo | Aftee交易序號  | 　　|
| PayTime | 付款日期時間 | 格式: YYYY-MM-DD HH:II:SS  　　|

| 宅配到付 <br>(PaymentType=10)  | 說明 | 備註 |
| ----- | ----- | ----- |
| ShipTradeNo | UNi物流序號  | 　　|
| GoodsType | 寄件型態 | 1=常溫，2=冷凍，3=冷藏 |
| LgsType | 物流型態  | 固定為HOME=黑貓宅配 |
| ShipType | 通路類別 |固定為2=黑貓宅配 |
| ServiceType | 取件方式  |1=取貨付款 <br> 3=取貨不付款 |
| Consignee | 收件人姓名 | 　　|
| ConsigneeMobile | 收件人手機 | 　　|
| ConsigneeAddress | 收件人地址 | 　　|

| 街口支付 <br>(PaymentType=11)  | 說明 | 備註 |
| ----- | ----- | ----- |
| JKoTradeNo | JKoPay交易號碼  |  |
| JKoStrCupAmt | 店家街口券折抵  |  |
| JKoChannel | 支付工具  | account=儲值帳戶<br>bank=銀行帳戶<br>creditcard=信用卡 |
| PayTime | 付款日期時間 | 格式: YYYY-MM-DD HH:II:SS |

##### 錯誤代碼連結
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| 信用卡:CREDIT | Status開頭:CREDIT |  [錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼") |
| 虛擬帳號:ATM | Status開頭:ATM |  [錯誤代碼](https://docs.payuni.com.tw/web/#/7/46 "錯誤代碼") |
| 超商代碼:CVS | Status開頭:CVS |  [錯誤代碼](https://docs.payuni.com.tw/web/#/7/47 "錯誤代碼") |
