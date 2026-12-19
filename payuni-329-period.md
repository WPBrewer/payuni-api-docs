<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/329
> 版本：Ver1.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>續期收款幕後</font>

##### 簡要描述

- 消費者一次結帳 , 商店可設定週/月/年或自訂扣款日期 ,依據需求客製化首期與續期收款設定。。
- PAYUNi平台提供續期收款幕後機制，可滿足幕後API授權交易，會員須向PAYUNi提出申請，審核開通且綁定幕後授權IP即可使用。


##### 串接前置作業
- 請於PAYUNi平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID">(MerID)</A>申請開通所需要的支付工具。
- 登入PAYUNi平台後於取得協助目錄下可下載申請表單向PAYUNi提出機制申請，審核通過後即可串接。
- 測試區：` https://sandbox.payuni.com.tw`
- 正式區：` https://www.payuni.com.tw`

##### 支付項目

| 支付項目 | 支援與說明 |
| ----- | ----- |
| 信用卡 |  一次付清：包含國內卡、國外卡


-------------------------------------------
續期收款幕後交易流程
- 續期幕後(非3D)：
<img src="https://imgur.com/yoNPQCo.png">

- 續期幕後(3D)：
<img src="https://imgur.com/Tmwx9J3.png">
-------------------------------------------
##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/period`
- 正式區：` https://api.payuni.com.tw/api/period`

- ※為配合國際組織與各收單銀行對網站SSL傳輸加密機制要求，敬請採用TLS v1.2以上協定。

##### 請求方式
- Http Post
- 請於header加入user-agent，建議內容為"payuni"

##### 串接金鑰
- 請登入PAYUNi平台檢視商店串接資訊取得 Hash Key及 Hash IV。

##### 測試區信用卡測試卡號
- 一次付清：4147631000000001，3560511000000001
- 卡號到期日及背面末三碼可任意填入


##### 請求參數
- Y=必要；C=選填
- 若未帶任何支付工具參數，則依據後台之開啟項目決定付款頁面啟用項目

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| MerTradeNo | Y | string | 商店訂單編號 |限制長度: 25<br>格式: [A-Za-z0-9-]<br>10分鐘內不可重複  |
|PeriodAmt| Y | int | 每期金額 |金額>1元　 　　|
|ProdDesc | Y |string| 商品說明|長度限制:500 格式:可透過半形分號(;)<br>帶入多個敘述  |
|CardNo | Y |string| 信用卡號碼|  |
|CardExpired | Y |string| 信用卡有效日期|格式:MMYY  |
|CardCVC | Y |string| 安全碼|  |
|PayerName | C | string | 付款人姓名 | |
|PayerPhone | C | int | 付款人電話 |  |
|PayerEmail | Y | string | 付款人Email | 格式:信箱格式 |
|PeriodType |Y,C |string | 扣款週期 |week=每週<br>month=每月<br>year=每年<br>若商店自訂扣款設定無須帶入此參數|
| PeriodDate |Y,C| string | 扣款日期 |1.依扣款週期帶入指定值<br>2.week請帶入數字1~7其中一個,代表星期一~日<br>3.month請帶入數字1~31其中一個,代表每月1號~31號，若當月沒該日期則由該月最後一天做為扣款日期<br>4.year請帶入YYYY-MM-DD,例：2023-09-22代表2023年起，每年的9月22日執行扣款<br>5.若商店自訂扣款設定無須帶入此參數 |
| PeriodTimes|Y,C | string | 扣款期數| 1.執行信用卡扣款交易的次數(上限900) <br> 2.若商店自訂扣款設定無須帶入此參數  |
| Date |Y,C | string |自訂扣款日期 |1.提供商店在續期收款週期使用更有彈性；提供商店自訂扣款設定 <br> 2.商店自訂扣款日期與期數 YYYY-MM-DD  例如:商店扣款3期，帶入日期如下  2023-10-17,2023-10-30,2023-11-12    |
| FAmt| C | int |首期金額 | 未帶入視同每期金額扣款，金額>1元 |
| FType| Y | string |首期扣款設定|job=依原扣款排程<br> build=訂單建立當日<br> date=指定日期 <br> 首期日期設定非當日會以首次1元授權綁定信用卡 <br> 商店使用自訂扣款設定請帶入=job(依原扣款排程 |
| FDate | C| string | 首期扣款日期 |FType =date 須帶入日期;格式為YYYY-MM-DD |
| NotifyURL | C | string |1.背景通知網址 將交易資料通知指定網址 <br>當付款人每期執行信用卡授權交易完成後，以幕後方式通知商店授權結果 <br>2.若此欄位為空值，則不通知商店授權結果 <br> 3.平台點選補觸發使用 | 格式: 完整網址<br>僅限80與443 port<br> 請參考 [每期授權通知](https://docs.payuni.com.tw/web/#/7/306 "每期授權通知") |
| API3D| C | int | 幕後強制3D |1=幕後強制3D；API3D僅於首次請求建立訂單;後續續期無3D |
| ReturnURL| C | string |返回指定網址 僅於API3D=1時使用,於3D頁面完成後導回指定網址  |格式: 完整網址|
|UserIP| C |string |消費者IP 若有帶入則會列入全平台風險管控機制，協助阻擋異常交易 ||
| Cardholder | C | int | 啟用信用卡3D交易時需輸入持卡人英文名稱，供發卡行驗證 | 預設不啟用<br>1=啟用 |





##### 返回參數
| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/307 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密") |

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br/>若失敗請參考>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/307 "錯誤代碼") |
| Message | 狀態說明 | 授權成功=信用卡授權成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/307 "錯誤代碼") |
| MerID | 商店代號 | 　　|
| MerTradeNo|商店訂單編號 | 限制長度: 25 <br>格式: [A-Za-z0-9-] 　|
|PeriodTradeNo | 續期收款單號 | 商店與消費者約定交易，成立一筆續期收款單號；一筆續期收款單號將會有多期扣款。　　|
|TradeNo | UNI序號 | |
| AuthTime| 授權時間 | 格式: HHIISS　　|
| AuthDay| 授權日期 | 格式: YYYYMMDD　　|
| PeriodAmt |每期金額 |  |
| DateList | 扣款日期列表 |待授權的日期列表 |
|FAmt | 首期金額 |未帶入視同每期金額扣款 |
|AuthAmt| 首次授權金額 |首期日期設定非當日會以首次1元授權綁定信用卡 |
| ResCode | 回應碼| |
|ResCodeMsg | 回應碼敘述 |
| AuthCode | 授權碼 | 　　|
| AuthBank | 授權銀行(代碼) | 　　|
| AuthBankName | 授權銀行(名稱) | 　　|
| CardBank | 發卡銀行(代碼)|若為國內發卡行則為銀行代碼(3碼) 若非國內發卡行則為”-“ |
| AuthType |授權類型 |1=信用卡一次付清 |
| Card6No |卡號前六碼 | |
| Card4No |卡號後四碼 | |
| CardExpired | 信用卡有效日期 | 　　|

| 強制3D<br>(API3D=1) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=建立幕後3D成功<br> 若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")|
| Message | 狀態說明 | 建立幕後3D成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/45 "錯誤代碼")|
| URL | 強制3D導頁網址 | 　　|

##### 每期授權通知

| 續期收款每期授權 |
| ----- |
| 每期授權會以Notify通知結果，請參考 [每期授權通知](https://docs.payuni.com.tw/web/#/7/306 "每期授權通知") |

