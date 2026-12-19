<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/512
> 版本：API Ver 3.0 / JS SDK Ver 2.0 ｜ 擷取日期：2026-12-19

# <font color=5c3A93>  免跳轉支付元件(UNi Embed) </font>

### 簡要描述
---

- 免跳轉元件提供給商店及代理商網站，使用iframe方式，嵌入支付元件進行付款作業，目前僅提供信用卡支付工具使用。

- 串接前請先進行前置作業的申請，並且依照本文件的步驟，進行免跳轉支付元件串接及參數設定。

### 串接前置作業
---
#### 功能開通申請
- 一般商店：請於 PAYUNi 平台註冊會員，並且建立收款商店，取得商店代號<a href="#MerID"> (MerID) </A>申請開通所需要的支付工具。
測試區：` https://sandbox.payuni.com.tw`
正式區：` https://www.payuni.com.tw`

- 串接免跳轉元件前，會員必須提出申請，請聯繫客服或是商務人員，提出免跳轉元件申請並設定限定IP，開通後即可進行串接。

- 代理商：申請代理商合作資格並且與統一金流平台簽訂相關代理商合作業務契約，請於 PAYUNi 平台註冊會員，申請開通所免跳轉元件功能。相關申請文件可至申請書下載區下載。

#### 環境要求
- 自 PAYUNi API 取得 SDK_TOKEN（有效期限 10 分鐘）
- 支援 JavaScript 的現代網頁瀏覽器
- 安全的 HTTPS 連線環境
<br>

### 支援交易類型
---
#### 信用卡: 支援 Visa、MasterCard、JCB、銀聯卡

| 類型 |  備註 |
| ----- | ----- |
| 一次付清 | 包含國內卡、國外卡 |
| 分期付款 | 包含3期、6期、9期、12期、18期、24期、30期 ([各銀行支援期數](https://www.payuni.com.tw/bank-info-inst "各銀行支援期數")) |

- 信用卡記憶卡號：可提供持卡人在付款時選擇是否記憶卡號與到期日，以利下次支付時於結帳頁面自動帶出卡號

*  信用卡Token
    * 包含約定信用卡，及強制約定信用卡功能
    * 首次交易時持卡人與商店進行信用卡 Token交易，並且完成信用卡約定，爾後商店使用該信用卡 Token，即可採用幕後方式進行該約定之授權交易
    * 此功能可達到自訂排程，不定期不定額授權交易
    * 使用此功能需先向 PAYUNi 平台申請審核開通且綁定 IP
    * 後續Token交易請參考[信用卡幕後Token交易](https://docs.payuni.com.tw/web/#/7/522 "信用卡幕後Token交易")

#### 測試區信用卡測試卡號
- 一次付清：4147631000000001，3560511000000001
- 一次付清(模擬3D交易ECI值不符主動取消授權)：4147631000000002，3560511000000002
- 分期付款：3560562000000001，4147632000000001(不支援9期)，3560512000000001(不支援9期)
- 卡片到期日及背面末三碼可任意填入


<br>
### 免跳轉支付元件交易流程
---

#### **免跳轉支付(3D)**
<img src="https://docs.payuni.com.tw/Public/Uploads/2025-09-30/68db735a3857e.jpg">

<br>

#### **免跳轉支付(非 3D)**
<img src="https://docs.payuni.com.tw/Public/Uploads/2025-09-30/68db736011821.jpg">


<br>

### 取得交易 SDK TOKEN
---
- 進行交易前，須先透過 PAYUNi API 取得 SDK TOKEN，使用時效為 10 分鐘

#### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/iframe/token_get`
- 正式區：` https://api.payuni.com.tw/api/iframe/token_get`

- ※為配合國際組織與各收單銀行對網站 SSL 傳輸加密機制要求，敬請採用 TLS v1.2 以上協定。

#### 請求方式
- HTTP POST
- 請於 header 加入 user-agent，建議內容為`payuni`

#### 串接金鑰
- 請登入 PAYUNi 平台檢視商店串接資訊取得 Hash Key 及 Hash IV。
- 如使用代理商金鑰串接時，請登入 PAYUNi 平台>代理商專區> 合約及基本資料，取得串接金鑰 Hash Key及 Hash IV。<br/>

<font color=#ff0000>如使用代理商金鑰串接時，需增加請求參數 IsPlatForm=1 且與 MerID   Version   EncryptInfo  HashInfo 同層</font>

#### 請求参数
- Y=必要；C=選填

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 3.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| IFrameDomain | Y | string | 使用元件之限定網域名稱(Domain) | 格式: 填入網域限https，網域名稱只能包含中文、a-z、0-9 和 – (連字號)。不能在標籤開頭或結尾指定連字號<br>範例：https://www.payuni.com.tw |


##### 首次信用卡Token交易請求參數

- Y=必要；C=選填
- 若有需要使用首次信用卡Token交易，在請求參數項目中需帶入以下三項參數。
- 信用卡 Token 類型包含：約定信用卡、強制約定信用卡、記憶記憶信用卡號及到期日
- 約定信用卡及強制約定信用卡完成後，可從 [信用卡Token查詢(約定)(CREDIT)](https://docs.payuni.com.tw/web/#/7/40 "信用卡Token查詢(約定)(CREDIT)") 查詢已約定的 CreditHash。
- 後續Token交易請參考[信用卡幕後Token交易](https://docs.payuni.com.tw/web/#/7/522 "信用卡幕後Token交易")

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| UseTokenType | C | int | 信用卡 Token 類型<br>如需使用信用卡Token交易，此參數為必填 | 1=約定信用卡，至付款頁面時消費者可自行取消約定<br>2=記憶卡號功能，預設為記憶卡號+到期日<br>3=強制約定信用卡，消費者無法取消 |
| CreditToken | C | string | 信用卡Token<br>如有使用 `UseTokenType` 參數，此參數為必填。<br>付款人綁定資料使用，例：會員編號、Email、手機等 | 長度限制: 200<br> 格式: [A-Z a-z 0-9 @.#$%_-+] |
| CreditTokenType | C | int | 信用卡 Token 紀錄類型，預設為會員。<br>會員:<br>會員旗下所有商店代號共用此Token<br>商店:<br>僅限於首次交易商店代號可使用此Token | 1=會員<br>2=商店 |


#### 返回參數

| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br>若失敗請參考<br>[錯誤代碼](https://docs.payuni.com.tw/web/#/7/156 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 3.0 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=取得Token成功<br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼")|
| Message | 狀態說明 | 成功=取得token成功 <br>若失敗請參考 [錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| Token | SDK_Token  | uniPayment Javascript SDK 驗證參數 |
| TokenExpired | Token 逾期時間 | 超過10分鐘為逾期 |


</br>

### 串接 uniPayment Javascript SDK
---

#### SDK引入規範
- 僅可使用 PAYUNi 官方提供的 JavaScript SDK

- SDK 位址：https://vendor.payuni.com.tw/sdk/uni-payment.js

#### 安全性考量
- 禁止下載 uni-payment.js 至自有主機託管

- 因應 Content-Security-Policy，請將下列下列網域設定至 script-src, frame-src 中
正式環境: `https://vendor.payuni.com.tw`
測試環境: `https://sandbox-vendor.payuni.com.tw`

- 若有串接Ver 1.0 版本，可移除 v1.0 版的 `https://api.payuni.com.tw` ,` https://sandbox-api.payuni.com.tw`


### 基本設定
---
#### 1. 引入 SDK 腳本

```html
<script src="https://vendor.payuni.com.tw/sdk/uni-payment.js"></script>
```
#### 2. 設置 HTML 元素

```html
<div class="payment-form">
    <div class="form-group">
        <label>信用卡號碼</label>
        <div id="put_card_no"></div>
    </div>
    <div class="form-group">
        <label>有效期限</label>
            <div id="put_card_exp"></div>
    </div>
    <div class="form-group">
        <label>安全碼</label>
        <div id="put_card_cvc"></div>
    </div>
</div>
```


#### 3. 配置 SDK

```javascript
const options = {
    env: "P",  // P: 正式環境, S: 測試環境
    useInst: false, 
    elements: {
        CardNo: "put_card_no",
        CardExp: "put_card_exp",
        CardCvc: "put_card_cvc"
    },
    style: {
        color: "#000000",
        errorColor: "#FF0000",
        fontSize: "14px",
        fontWeight: "400",
        lineHeight: "24px"
    }
};

// SDK_TOKEN 由後端串接 PAYUNi API 所取得 
const payuniSDK = UniPayment.createSession(SDK_TOKEN, options);
```

| 參數 | 種類 | 說明 | 必填  | 預設 |
|---|---|---|---|---|
|env |String | 使用環境(P 為正式，S 為測試)|否|P|
|useInst|Boolean | 是否使用分期|否| false|
|elements |Object | 設定連動相關 div ID|是|如上範例|
|style |Object | 設定預設的 input style|否| 如上範例|

#### 4. 檢查連線並產生輸入元件

連線成功後將會在頁面上看到信用卡交易相關的輸入元件，若未正確顯示輸入元件請確認取得的錯誤訊息，並對照錯誤代碼表

```javascript
async function startProcess() {
    try {
      let resp = await payuniSDK.start()
      console.log("連線成功:", resp);
    } catch (error) {
      console.error("連線失敗:", error);
      // 可以取得 error.message 作客製化錯誤處理, 範例如下:
      // if (error.message === "Code 1008") alert("iframe 連線超時(timeout), 請重新整理")
    }
}
//執行連線
startProcess()
```

##### 來源驗證機制 (段落排版參考下圖)

- 免跳轉支付元件會檢查當前網站的來源 (origin) 是否與商店取得 Token 時的 IFrameDomain 一致，確保僅合法商店頁面能載入支付元件。
- 若使用者啟用了隱私權設定較嚴格的瀏覽模式（如 Safari 私密瀏覽），瀏覽器可能會隱藏來源資訊，導致無法進行驗證。
- 在無法驗證來源的情況下，系統不會中斷輸入流程，但會於信用卡號輸入框下方顯示警語，提醒使用者確認頁面來源。

<img src="https://i.meee.com.tw/M8Q6LUC.png">



### 事件處理

`onUpdate` 可取得使用者輸入表單的狀態方法或其他事件處理機制

```javascript
payuniSDK.onUpdate(function (update) {
    const { status, event, data } = update;
    
    // 表單驗證狀態處理
    if (status) {
        // 從 status 取得元件的輸入狀態與驗證狀態
        // {
        //     "CardNo": null,
        //     "CardExp": true,
        //     "CardCvc": true
        // }
        
    }
    
    // 特定事件處理
    if (event === "useTokenType") {
        // ... 記憶卡號相關邏輯
    }
});
```

#### onUpdate 回調函數
|屬性|類型|說明|
|---|---|---|
|callback | `function(update: Object)`|當有更新時被調用的回調函數|
|update.status|`Object`|輸入元件的輸入狀態|
|update.event|`String`|SDK 會出現的相關事件，對應相關 `data`|
|update.data|`Object`|因應事件會有的相關資料|


##### status 類型
  | 名稱 | 內容 |
| -------- | -------- |
| update.status.CardNo| <table><tbody><tr><td>true</td><td>欄位已填好，並且沒有問題</td></tr><tr><td>null</td><td>欄位還沒有填寫</td></tr><tr><td>false</td><td>欄位有錯誤，input view 的輸入框會顯示 errorColor 設定的顏色 </td></tr><tr><td>typing</td><td>使用者正在輸入中</td></tr></tbody></table> |
| update.status.CardExp| <table><tbody><tr><td>true</td><td>欄位已填好，並且沒有問題</td></tr><tr><td>null</td><td>欄位還沒有填寫</td></tr><tr><td>false</td><td>欄位有錯誤，input view 的輸入框會顯示 errorColor 設定的顏色 </td></tr><tr><td>typing</td><td>使用者正在輸入中</td></tr></tbody></table>     |
| update.status.CardCvc   | <table><tbody><tr><td>true</td><td>欄位已填好，並且沒有問題</td></tr><tr><td>null</td><td>欄位還沒有填寫</td></tr><tr><td>false</td><td>欄位有錯誤，input view 的輸入框會顯示 errorColor 設定的顏色 </td></tr><tr><td>typing</td><td>使用者正在輸入中</td></tr></tbody></table>     |
  ##### event 類型
  |名稱|說明|
  |---|---|
  |useTokenType | 當此交易會使用到記憶卡號/約定信用卡/強制約定信用卡時可取得此參數|

  ##### data 類型
  
  `useTokenType`相關:  

  |名稱|說明|
  |---|---|
  |tokenType | 本次交易是否啟用 "1" = 約定信用卡, "2" = 記憶卡號快速交易, "3" = 強制約定信用卡|
  |tokenTypeText | checkbox 的說明文字, 可參考使用|
  |cardNo | 快速記憶的卡號 (tokenType = &#039;2&#039; 才會有, 第一次交易沒有卡號時, 則為 `null`)|


### 交易流程

當使用者輸入完資料，並透過 `onUpdate()` 回傳的 `status` 皆為 `true` 時，即可使用 `getTradeResult()`方法執行交易流程。  .

#### 1. 取得信用卡綁定 TOKEN 結果
```javascript
// 基本一次付清
async function processPayment() {
    try {
      const result = await payuniSDK.getTradeResult();
      console.log("取得信用卡號綁定 TOKEN 結果:", result);
      // 取得成功後再將原始的 SDK_TOKEN 進行幕後交易授權
    } catch (error) {
      console.error("信用卡號綁定 TOKEN 失敗:", error);
      // 建議於此處進行 Error Handle
    }
}

// 進階配置範例:商店可使用的分期、記憶卡號資訊取得方式請參考進階功能
const paymentConfig = {    
    cardInst: 3,     // 分期期數
    useDefault: true, // 使用信用卡記憶卡號進行快速結帳
};
await payuniSDK.getTradeResult(paymentConfig);

// 單一功能配置範例
await payuniSDK.getTradeResult({ cardInst: 12 }); // 僅設定 12 期分期
```

配置參數說明：

| 屬性名稱 | 類型 | 說明 | 預設 |
|---|---|---|---|
| cardInst | Number | 要使用的分期期數；需先透過 `getCardAcceptInfo()` 取得可分期期期數|預設為: 1，有開啟分期付款才有效 |
| useDefault | Boolean | 使用記憶卡號交易，會忽略 `CardNo` 的輸入值| 預設為: false ，當已啟用記憶卡號時應設為 true |


`getTradeResult()` 回傳格式說明：  

|參數|說明|
|---|---|
|EncryptInfo | 加密後的訊息|
|HashInfo | 加密後的訊息|
|MerID | 商店 ID|
|Status | 狀態|
|Version | 版本|

#### 2. 幕後交易
- 取得信用卡綁定 TOKEN 結果後，使用`原交易TOKEN(SDK_TOKEN)`，進行幕後交易授權。
- 3D 交易於`API3D`參數帶入值，進行3D網址導轉與交易授權，交易結果由`NotifyURL`返回。

<font color=#ff0000>如使用代理商金鑰串接時，需增加請求參數 IsPlatForm=1 且與 MerID   Version   EncryptInfo  HashInfo 同層</font>

##### 請求 URL
- 測試區：` https://sandbox-api.payuni.com.tw/api/iframe/merchant_trade`
- 正式區：` https://api.payuni.com.tw/api/iframe/merchant_trade`

| 參數 | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| <div id="MerID">MerID</div> | Y | string | 商店代號 | 　　|
| Version | Y | string | 版本 | 固定 1.0 |
| EncryptInfo | Y | string | AES加密字串  | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |
| HashInfo | Y | string | SHA256加密字串 | 請參考<br>[資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")<br>[資料加密陣列](https://docs.payuni.com.tw/web/#/7/56 "資料加密陣列") |

| 參數<br>(EncryptInfo) | 必要 | 類型 | 說明 | 備註 |
| ----- | ----- | ----- | ----- | ----- |
| MerID | Y | string | 商店代號 | 　　|
| MerTradeNo | Y | string | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] <br>10分鐘內不可重複 |
| Token | Y | string | SDK_Token | 由 `token_get` API 取得 |
| TradeAmt | Y | int | 訂單金額 | 請參考 [訂單金額限制說明](https://docs.payuni.com.tw/web/#/7/170 "訂單金額限制說明")　　|
| Timestamp | Y | int | 時間戳記 | 格式: time() |
| ReturnURL | C | string | 前景通知網址<br>付款完成返回指定網址(Form Post)<br>若空值，付款後呈現 PAYUNi 付款結果頁<br>交易結果請以NotifyURL為主 | 格式: 完整網址 |
| NotifyURL | C | string | 背景通知網址<br>將交易資料通知指定網址 | 格式: 完整網址<br>僅限80與443 port |
| UsrMail | Y | string | 消費者信箱 | 格式: 信箱格式 |
| ProdDesc | Y | string | 商品說明 | 長度限制: 550，若超出則系統將自動截斷移除<br> 格式: 可透過半形分號(;)帶入多個敘述 |
| API3D | C | int | 指定3D | 1=指定3D<br>當商店信用卡3D設定為關閉3D時，可帶入此參數表示此筆交易指定使用3D交易 |
| BuyerHash | C | string | 買方會員已綁定 Hash<br>交易時帶入買方 Hash 可完成買方驗證及交易綁定 | 註：買方 Hash 經由 UPP 交易使用 BuyerToken 綁定後取得 |
| CarrierType | Y,C | string | 發票載具類別 | 如需開立發票此參數必帶，無須開立則不用帶此參數。<br>3J0002 = 手機條碼<br>CQ0001 = 自然人憑證<br>amego = 會員載具<br>Donate = 捐贈碼<br>Company = 公司發票<br> |
| CarrierInfo | Y,C | string | 載具內容 | 當 CarrierType 為3J0002、CQ0001、Donate、Company 時,此欄必需填入對應資訊。<br>例如：CarrierType=3J0002時，CarrierInfo需填手機條碼(含/)<br>CarrierType=CQ0001時，CarrierInfo需填自然人憑證<br>CarrierType=Donate時，CarrierInfo需填捐贈碼<br>CarrierType=Company時，CarrierInfo需填統編<br>CarrierType=amego時，此欄位免填 |
| InvBuyerName | Y,C | string | 買方名稱或公司抬頭 | 當 CarrierType 有帶參數時，此欄位必填。 |
| UserIP | C | string | 消費者IP<br>若有帶入則會列入全平台風險管控機制，協助阻擋異常交易 | 格式: 支援IPv4 和 IPv6 格式 |

#### 返回參數

| 參數 | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br>若失敗請參考<br>[錯誤代碼](https://docs.payuni.com.tw/web/#/7/156 "錯誤代碼")|
| MerID | 商店代號 | 　　|
| Version | 版本 | 固定 1.2 |
| EncryptInfo | 加密字串 | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|
| HashInfo | 加密 Hash | 請參考 [資料加解密](https://docs.payuni.com.tw/web/#/7/29 "資料加解密")|

| 參數<br>(EncryptInfo) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=成功<br>UNKNOWN=等待授權結果逾期<br>UNAPPROVED=訂單待確認，買家會員資格審查中<br> 若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼") |
| Message | 狀態說明 | 授權成功=信用卡授權成功<br>(CVS)建立成功=超商代碼取號成功<br>(ATM)建立成功=ATM轉帳取號成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼")<br/>UNKNOWN=系統忙碌中，尚未確認交易結果<br>當60秒無收到銀行回應會先回覆UNKNOWN，後續若有取得交易結果會Notify至NotifyURL，或建議可於15分鐘後發動交易查詢確認交易狀態 |
| MerID | 商店代號 | 　　|
| MerTradeNo | 商店訂單編號 | 限制長度: 25<br> 格式: [A-Za-z0-9_-] |
| Gateway | 交易標記 | 9=免跳轉支付元件(IFrame) |
| TradeNo | UNi序號 | 　　|
| TradeAmt | 訂單金額 | 　　|
| TradeStatus | 訂單狀態 | 1=已付款<br>2=付款失敗<br>3=付款取消<br>8=訂單待確認|
| PaymentType | 支付工具 | 1=信用卡 |
| CardBank | 發卡銀行(代碼) | 若為國內發卡行則為銀行代碼(3碼)，若非國內發卡行則為"-" |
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
| AuthType | 授權類型 | 1=一次<br>2=分期<br>7=銀聯 |
| AuthDay | 授權日期 | 格式: YYYYMMDD |
| AuthTime | 授權時間 | 格式: HHIISS |
| CreditHash | 信用卡Token Hash | Token專用返回參數有 CreditToken 且授權成功才會壓碼 |
| CreditLife | 信用卡Token 有效日期 | 格式: MMYY |
| CoBrandCode | 聯名卡代號 | 聯名卡交易識別代號(需事先設定) |

| 強制3D<br>(API3D=1) | 說明 | 備註 |
| ----- | ----- | ----- |
| Status | 狀態代碼 | SUCCESS=建立幕後3D成功<br> 若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼")|
| Message | 狀態說明 | 建立幕後3D成功<br>若失敗請參考[錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼")|
| URL | 強制3D導頁網址 | 　　|



### SDK 自訂樣式
當 input 欄位處於 focus 狀態時，SDK 會自動加上 `form-input-focus` class。您可以透過自訂 CSS 來設定 focus 狀態的樣式：
```css
  .form-input-focus {
    border-color: #ffffff;
    outline: 0;
    -webkit-box-shadow: inset 0 1px 1px rgba(0, 0, 0, .075), 0 0 8px #0485ff73;
    box-shadow: 0px 0px 4px 0.1rem #0485ff73;
  }
```

### 進階功能

#### 信用卡分期付款

使用 `getCardAcceptInfo()` 取得可用的分期期數發卡銀行。您需自行建立分期期數的選擇元素或是顯示可用分期資訊。
- 注意：需等待 `payuniSDK.start()` 完成後才能呼叫此方法。

```javascript
try {
    // 取得分期相關資訊
    const info = await payuniSDK.getCardAcceptInfo();
    // 分期資訊範例
    // info.CreditInst = {
    //     "3": "中信、台新、國泰...",
    //     "6": "中信、台新、國泰...",
    //     "12": "中信、台新、國泰..."
    // }
} catch (error) {
    console.error("取得資訊失敗:", error);
}
```
回傳資料說明：  

|參數|類型|說明|
|---|---|---|
|CreditInst |Object| 分期資訊，key 為期數，value 為支援銀行清單 |

#### 記憶卡號、約定信用卡與強制約定信用卡
##### 1. 設置 HTML 元素
- 使用記憶卡號和約定信用卡相關功能時，需要消費者勾選啟用與否，請預先設置產生核取方塊的 HTML 容器以及文案顯示位置
- `for="type-checkbox"`的設置可讓使用者點擊文字時同時點擊核取方塊
- 為配合 `payuniSDK.onUpdate` 顯⽰，可先將 `token_type_checkbox_area` 設定隱藏
```html
<div id="token_type_checkbox_area" style="display: flex; align-items: center; display: none;">
  <div id="put_token_type" style="display: flex; align-items: center;">
    <!-- 按照 useTokenType 值決定是否在此容器產生 checkbox 選項-->
  </div>
  <label id="token_type_text" for="type-checkbox" style="margin-left: 8px;">
    <!-- 此區域您可放置 token_type_text 預設文字或是其他  -->
  </label>
</div>
```
##### 2. 配置 SDK 初始化參數
在 SDK 初始化配置中綁定記憶卡號與約定信用卡使用的核取方塊的 HTML 容器 `id`
```javascript
const options = {
    ...
    elements: {
        CardNo: "put_card_no",
        CardExp: "put_card_exp",
        CardCvc: "put_card_cvc",
        CardTokenType: "put_token_type" // 新增此項
    },
    ...
};
```
##### 3. `onUpdate` 事件處理
串接時若有傳送`creditToken`欲進行信用卡記憶卡號或約定信用卡交易時，`onUpdate` 回傳的 `update.event` 為 `useTokenType`，並可自 `update.data`取得相關設定值。
```javascript
  payuniSDK.onUpdate(function (update) {
      const { status, event, data } = update;
      // 表單狀態處理
      if (status) {
          // ... 表單驗證相關邏輯
          // 若使用者要使用記憶過的卡號進行交易，可忽略 CardNo 為 null 的驗證狀態
          
      }
      // 特定事件處理
      if (event === "useTokenType") {
          // 獲取事件時才顯示 checkbox 區域元件
          document.getElementById("token_type_checkbox_area").style.display = "flex"
          // 啟用記憶卡號，且已綁定成功後，SDK 會在第二次開始，透過 cardNo 回傳綁定要快速結帳的記憶卡號
          if (data.tokenType === "2" && data.cardNo !== null) {
            // 您可在此做相對應的畫面處理，例如在頁面顯示已綁定卡號並提供選取按鈕讓使用者自行決定是否使用此綁定卡號交易
          }
          setTimeout(() => {
            // 顯示 checkbox 的文案
            if (data.tokenTypeText) document.getElementById("token_type_text").innerHTML = data.tokenTypeText
          }, 100)
          return
      }
  });
```

- 記憶卡號:
  - 您可自行決定是否要顯示卡號輸入框讓使用者不使用記憶卡號而是重新輸入卡號，或是參考[詳細範例](https://github.com/payuni/UNiEmbed-uniPayment)
  - SDK 會取得核取方塊的值，判斷是否要記憶卡號，請確保初始化參數的`CardTokenType`有設定顯示核取方塊的容器 `id`
  - 若您串接時設定記憶卡號包含到期日，則 SDK 會將到期日自動帶入 `put_card_exp` 輸入框
  - `update.data`回傳值
     - 第一次使用`creditToken`啟用信用卡記憶卡號時
     ```javascript
     {
       cardNo: null,
       tokenTypeText: "記錄此張信用卡下次即可快速結帳",
       tokenType: "2"
     }
     ```
     - 同組 `creditToken` 第二次開始進行信用卡記憶卡號快速交易
     ```javascript
     {
       cardNo: "414712******2716", // 回傳經過隱碼的卡號
       tokenTypeText: "記錄此張信用卡下次即可快速結帳", // 如果使用者要更新記憶卡號可搭配顯示選項文字
       tokenType: "2"
     }
     ```
- 約定信用卡/強制約定信用卡
  - 在一般約定信用卡時，SDK 會取得核取方塊的值，判斷使用者是否同意使用約定信用卡交易，請確保初始化參數的`CardTokenType`有設定顯示核取方塊的容器 `id`
  - `update.data`回傳值
    - 約定信用卡交易 
      ```javascript
      {
        cardNo: null,
        tokenTypeText:"本次交易完成後，商店即可透過 PAYUNi 平台綁定信用卡以方便您日後付款，您的卡號將於 PAYUNI 平台加密存放，商店無法取得您的完整卡號，請安心交易。",
        tokenType: "1"
      }
      ```
    - 強制約定信用卡交易 
      - 使用強制約定時將不產生核取方塊，強制進行約定信用卡綁定，你可自行決定是否顯示`tokenTypeText`
      ```javascript
      {
        cardNo: null,
        tokenTypeText: "本次交易完成後，商店即可透過 PAYUNi 平台綁定信用卡以方便您日後付款，您的卡號將於 PAYUNI 平台加密存放，商店無法取得您的完整卡號，請安心交易。", 
        tokenType: "3"
      }
      ```

##### 4. 使用信用卡記憶卡號交易
當使用 `getTradeResult` 時, 可以在帶入參數 config 加入 `useDefault` (boolean, 預設為 false)  
當其值為`true`時,  並且`useTokenType`事件的 data 含有 `cardNo` 時, 就會使用原本快速記憶過的信用卡 (不會管`CardNo`的 input 值)。
```javascript
  async function processPayment() {
    try {
      const result = await payuniSDK.getTradeResult({
        useDefault: true // 設置 true 為 要使用 記憶過的信用卡
      });
      console.log("取得信用卡號綁定 TOKEN 結果:", result);
      // 取得成功後再將原始的 TOKEN 進行幕後交易授權
    } catch (error) {
      console.error("信用卡號綁定 TOKEN 失敗:", error);
      // 建議於此處進行 Error Handle
    }
}
```
##### 5. 取得記憶卡號或約定信用卡的核取方塊文字
您也可以單獨使用`getTokenTypeText()`取得記憶卡號或約定信用卡的核取方塊文字
```javascript
  payuniSDK.getTokenTypeText(function (token_text) {
      document.getElementById("token_text").innerHTML = token_text
  });
```
### API 參考

#### UniPayment 類別
初始化 SDK 的主要類別

|名稱|非同步(async)|參數|回調參數|返回值|說明|
|---|---|---|---|---|---|
|createSession | N|`token: String` <br> `initOption: Object`|-|`Object`|建立 iframe 連線|

#### SDK 實例方法
由 `UniPayment.createSession()` 返回的實例所提供的方法

|名稱|非同步(async)|參數|回調參數|返回值|說明|
|---|---|---|---|---|---|
|start | Y|-|-|`Promise<Object>` |驗證 origin 或 token，並顯示輸入框在頁面上|
|onUpdate | N|`callback: Function`|`update: Object`|`void` |獲取使用者輸入表單的狀態即 SDK 的觸發事件|
|getTokenTypeText | N|-|-|`String`|當使用記憶卡號或約定信用卡時，可取得相關文案設置在核取方塊旁或是其他提示位置 |
|getTradeResult | Y|`config: Object`|-|`Object`|進行交易並取得加密的交易結果|



### 錯誤處理

- 請開啟瀏覽器的開發者模式(F12)查看 Console Error

  - 當 SDK 接收參數與方法呼叫錯誤或提供錯誤或失效的 `SDK token`時會出現錯誤代碼
  	- 錯誤代碼請參考：[錯誤代碼](https://docs.payuni.com.tw/web/#/7/515 "錯誤代碼")
  - 未正確引用到 SDK, 請確認 script 網址是否正確
    - `Uncaught ReferenceError: UniPayment is not defined`
<br>
---
<br>
如需進一步支援或有任何問題，請聯繫 PAYUNi 技術支援團隊。
© 2025 PAYUNi Co., Ltd. All rights reserved.



