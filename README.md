# payuni-api-docs

PAYUNi 官方 ShowDoc 文件（item_id=7）的 Markdown 鏡像。檔案平鋪於 repo 根目錄，命名為 `payuni-{page_id}-{name}.md`。

來源站：[https://docs.payuni.com.tw/web/#/7](https://docs.payuni.com.tw/web/#/7)

每份文件開頭有來源標頭（原始網址、`page_title` 版本、擷取日期）。正文來自 ShowDoc `page_content`，並去掉開頭的 `[TOC]`。API 回傳的 HTML entity（例如 `&#039;`）維持原樣。

<!-- TOC:START -->
## 目錄

**修改記錄：** [修改記錄](payuni-25-changelog.md)

- [說明](payuni-24-overview.md)
- [PAYUNi SDK](payuni-67-sdk.md)
- [PAYUNi 購物車模組](payuni-79-cart-module.md)
- [信用卡交易狀態說明](payuni-153-credit-trade-status.md)
- [交易訂單金額限制說明](payuni-170-trade-amount-limit.md)
- [交易測試資料說明](payuni-374-test-data.md)
- **資料加解密**
  - [資料加密陣列](payuni-56-encrypt-array.md)
  - [PHP範例](payuni-29-encrypt-php.md)
  - [Node.js範例](payuni-312-encrypt-nodejs.md)
  - [Java範例](payuni-343-encrypt-java.md)
- **API**
  - **交易建立**
    - **整合式支付頁 (UNiPaypage)**
      - [Ver 2.0](payuni-34-upp.md)
    - **虛擬帳號幕後  (ATM)**
      - [Ver 1.3](payuni-36-atm.md)
    - **超商代碼幕後  (CVS)**
      - [Ver 1.3](payuni-37-cvs.md)
    - **LINE Pay幕後 (LINE Pay)**
      - [Ver 1.2](payuni-326-linepay.md)
    - **AFTEE幕後(AFTEE)**
      - [Ver 1.1](payuni-350-aftee-direct.md)
    - **街口支付幕後(JKoPay)**
      - [Ver 1.1](payuni-386-jkopay.md)
    - **信用卡免跳轉支付元件(UNi Embed)**
      - [版本差異說明](payuni-511-iframe-version-diff.md)
      - [API Ver 3.0 / JS SDK Ver 2.0](payuni-512-iframe.md)
      - [API Ver 2.0 / JS SDK Ver 2.0](payuni-513-iframe-v2.md)
    - **信用卡幕後Token交易(CREDIT)**
      - [V1.3](payuni-522-credit.md)
  - **交易查詢**
    - **單筆交易查詢**
      - [Ver 2.0](payuni-164-trade-query.md)
    - **多筆交易查詢**
      - [Ver 1.0](payuni-172-trade-finite-query.md)
  - **交易請退款 (CREDIT)**
    - [Ver 1.0](payuni-38-trade-close.md)
  - **交易取消授權 (CREDIT)**
    - [Ver 1.0](payuni-39-trade-cancel.md)
  - **信用卡Token查詢 (約定) (CREDIT)**
    - [Ver 1.0](payuni-40-credit-bind-query.md)
  - **信用卡Token取消 (約定/記憶卡號) (CREDIT)**
    - [Ver 1.0](payuni-41-credit-bind-cancel.md)
  - **交易確認**
    - **後支付**
      - [Ver 1.0](payuni-85-aftee-confirm.md)
  - **交易取消**
    - **超商代碼(CVS)**
      - [Ver 1.0](payuni-333-cancel-cvs.md)
  - **交易退款**
    - **愛金卡 (ICASH)**
      - [Ver 1.0](payuni-72-icash-refund.md)
    - **後支付 (AFTEE)**
      - [Ver 1.0](payuni-84-aftee-refund.md)
    - **LINE Pay**
      - [Ver 1.0](payuni-300-linepay-refund.md)
    - **街口支付**
      - [Ver 1.0](payuni-377-jkopay-refund.md)
    - **分期趣請退款(GoGoPay)**
      - [Ver1.0](payuni-534-gogopay-close.md)
  - **非信用卡退款轉匯**
    - **請求交易**
      - [Ver 1.0](payuni-76-offline-refund.md)
    - **請求取消**
      - [Ver 1.0](payuni-77-offline-cancel-refund.md)
    - **請求頁面**
      - [Ver 1.0](payuni-381-offline-payment-refund.md)
  - **撥款提領查詢**
    - **撥款查詢**
      - [Ver 1.0](payuni-219-grant-query.md)
    - **提領查詢**
      - [Ver 1.0](payuni-231-withdraw-query.md)
  - **物流工具**
    - **物流單查詢**
      - [Ver 1.1](payuni-124-logistics-query.md)
    - **超商(7-ELEVEN)物流**
      - **超商門市地圖**
        - [Ver 1.1](payuni-103-logistics-ship-map.md)
      - **超商出貨單列印**
        - [Ver 1.0](payuni-123-logistics-print-label.md)
    - **黑貓宅配物流**
      - **產宅配編號並下載託運單PDF檔**
        - [Ver 1.0](payuni-269-home-delivery-get-obt-number-pdf.md)
      - **下載託運單PDF檔**
        - [Ver 1.0](payuni-270-home-delivery-download-pdf.md)
  - **續期收款**
    - **續期收款支付頁**
      - [Ver1.0](payuni-305-period-page.md)
    - **續期收款信用卡幕後**
      - [Ver1.0](payuni-329-period.md)
    - **續期收款狀態修改**
      - [Ver1.0](payuni-311-period-mdf-status.md)
    - **續期收款訂單內容修改**
      - [Ver1.0](payuni-316-period-modify.md)
    - **續期收款訂單查詢**
      - [Ver1.0](payuni-320-period-query.md)
    - **續期收款卡號修改-幕後**
      - [Ver1.0](payuni-330-period-exchange.md)
    - **續期收款卡號修改-支付頁**
      - [Ver1.0](payuni-331-period-exchange-page.md)
  - **優惠券**
    - **優惠券使用查詢**
      - [Ver 1.0](payuni-391-coupon-chk-use.md)
    - **優惠券全額折抵幕後API**
      - [Ver 1.0](payuni-392-coupon-pay.md)
  - **Notify**
    - **整合式支付 (UNiPaypage)Notify**
      - [Ver 1.0](payuni-80-upp-notify.md)
    - **一頁式支付 (UNiOnepage)**
      - [Ver 1.0](payuni-53-onepage-notify.md)
    - **虛擬帳號付款完成Notify**
      - [Ver 1.0](payuni-73-atm-notify.md)
    - **超商代碼付款完成Notify**
      - [Ver 1.0](payuni-74-cvs-notify.md)
    - **訂單失效通知Notify**
      - [Ver 1.0](payuni-75-order-expire-notify.md)
    - **超商物流貨態通知Notify**
      - [Ver 1.0](payuni-291-logistics-cvs-notify.md)
    - **黑貓宅配貨態通知Notify**
      - [Ver 1.0](payuni-274-logistics-home-notify.md)
    - **續期收款-付款完成Notify**
      - [Ver 1.0](payuni-306-period-notify.md)
    - **電子發票Notify**
      - [Ver 1.0](payuni-344-invoice-notify.md)
    - **優惠券發放Notify**
      - [Ver 1.0](payuni-390-coupon-notify.md)
    - **信用卡免跳轉支付元件Notify**
      - [Ver 1.0](payuni-514-iframe-notify.md)
    - **LINE Pay幕後 (LINE Pay) Notify**
      - [Ver 1.2](payuni-520-linepay-notify.md)
    - **街口支付幕後(JKoPay) Notify**
      - [Ver 1.1](payuni-521-jkopay-notify.md)
- **錯誤代碼**
  - [所有API通用錯誤代碼](payuni-156-error-common.md)
  - [交易建立 (整合式支付頁|UPP)](payuni-44-error-upp.md)
  - [交易建立(信用卡免跳轉支付元件)](payuni-515-error-iframe.md)
  - [交易建立 (虛擬帳號|ATM)](payuni-46-error-atm.md)
  - [交易建立 (超商代碼|CVS)](payuni-47-error-cvs.md)
  - [非信用卡退款轉匯](payuni-78-error-offline-refund.md)
  - [交易取消(超商代碼|CVS)](payuni-334-error-cancel-cvs.md)
  - [交易查詢](payuni-30-error-trade-query.md)
  - [交易建立 (信用卡|CREDIT)](payuni-45-error-credit.md)
  - [交易請退款 (信用卡|CREDIT)](payuni-43-error-trade-close.md)
  - [交易取消授權 (信用卡|CREDIT)](payuni-42-error-trade-cancel.md)
  - [信用卡綁定查詢 (約定) (CREDIT)](payuni-48-error-credit-bind-query.md)
  - [信用卡綁定取消 (約定/快速) (CREDIT)](payuni-49-error-credit-bind-cancel.md)
  - [交易建立 (愛金卡|ICASH)](payuni-70-error-icash.md)
  - [交易退款 (愛金卡|ICASH)](payuni-71-error-icash-refund.md)
  - [交易建立 (後支付|AFTEE)](payuni-81-error-aftee.md)
  - [交易確認 (後支付|AFTEE)](payuni-82-error-aftee-confirm.md)
  - [交易退款 (後支付|AFTEE)](payuni-83-error-aftee-refund.md)
  - [交易建立 (LINE Pay)](payuni-325-error-linepay.md)
  - [交易退款 (LINE PAY)](payuni-347-error-linepay-refund.md)
  - [交易建立 (街口支付 | JKoPay)](payuni-387-error-jkopay.md)
  - [交易退款（街口支付）](payuni-378-error-jkopay-refund.md)
  - [交易請退款(分期趣 | GoGoPay)](payuni-535-error-gogopay.md)
  - [物流相關錯誤代碼](payuni-119-error-logistics.md)
  - [續期收款建立](payuni-307-error-period.md)
  - [續期收款狀態修改](payuni-310-error-period-status.md)
  - [續期收款訂單內容修改](payuni-317-error-period-modify.md)
  - [續期收款卡號修改](payuni-328-error-period-exchange.md)
  - [續期收款訂單查詢](payuni-318-error-period-query.md)
  - [撥款提領查詢](payuni-220-error-grant-withdraw.md)
  - [OPEN POINT](payuni-315-error-open-point.md)
  - [優惠券使用查詢](payuni-393-error-coupon-chk-use.md)
  - [優惠券全額折抵幕後API](payuni-394-error-coupon-pay.md)
- **銀行/超商代碼**
  - [銀行代碼](payuni-50-bank-codes.md)
  - [超商代碼](payuni-51-cvs-codes.md)
- **物流貨態狀態碼**
  - [物流貨態狀態碼](payuni-120-logistics-status-codes.md)
- **相關文件及申請書下載**
  - **金流簡介及操作手冊**
    - [下載](payuni-246-docs-manual.md)
  - **統一金流平台申請書**
    - [文件下載](payuni-245-docs-application.md)
  - **物流中心進退貨車輛工安規範**
    - [下載](payuni-292-docs-logistics-safety.md)
<!-- TOC:END -->

## 重新同步

需要 Python 3，只用標準庫：

```bash
python3 scripts/sync.py
```

腳本會：

1. `POST https://docs.payuni.com.tw/server/index.php?s=/api/item/info`（`item_id=7`）列出目錄
2. 對每個 `page_id` `POST ...?s=/api/page/info` 取回原文
3. 覆寫有變的頁、新增官方有但 repo 沒有的頁
4. 列出 repo 有、官方目錄已無的頁，**不刪檔**
5. 內容沒變的頁保留原本擷取日期，所以重跑應為 no-op
6. 依官方目錄重寫 `<!-- TOC:START -->` … `<!-- TOC:END -->` 之間的目錄，不改 marker 以外的 README 內容

結束時會印出 updated / added / unchanged / gone_from_site / failed。

單頁來源格式：`https://docs.payuni.com.tw/web/#/7/{page_id}`
