<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/29
> 版本：PHP範例 ｜ 擷取日期：2026-12-19

##### 簡要描述
- PHP Aes 加解密範例
- 建議PHP版本需為7.1.0以上

##### 加密 Function
```
function Encrypt(array $data = [], string $merKey = "", string $merIV = "")
{
    $tag = ""; //預設為空
    $encrypted = openssl_encrypt(http_build_query($data), "aes-256-gcm", trim($merKey), 0, trim($merIV), $tag);
    return trim(bin2hex($encrypted . ":::" . base64_encode($tag)));
}
```

##### 解密 Function
```
function Decrypt(string $encryptStr = "", string $merKey = "", string $merIV = "")
{
    list($encryptData, $tag) = explode(":::", hex2bin($encryptStr), 2);
    return openssl_decrypt($encryptData, "aes-256-gcm", trim($merKey), 0, trim($merIV), base64_decode($tag));
}
```

##### Hash Function
```
$merKey="12345678901234567890123456789012";
$merIV="1234567890123456";
$encryptStr="加密後字串(可參考範例)";
strtoupper(hash("sha256", "$merKey$encryptStr$merIV"));
```

##### 加解密 Key (範例)
```
AesKey="12345678901234567890123456789012";
AesIV="1234567890123456";
```

##### 加密範例
```
<?php
//  加密資料
$encryptArr = [
    "MerID" => "AAA",
    "MerTradeNo" => "BBB",
];
//  KeyIV
$merKey = "12345678901234567890123456789012";
$merIV  = "1234567890123456";
//  加密字串
$encryptStr = Encrypt($encryptArr, $merKey, $merIV);
//  結果 47396636346f66735853533167396942344f587a3775696b34752b596e70452b3a3a3a4373354a5a5143306b7153467531354c6e6f554a69773d3d
print_r($encryptStr);
?>
```

##### 解密範例
```
<?php
//  KeyIV
$merKey = "12345678901234567890123456789012";
$merIV  = "1234567890123456";
//  加密字串
$encryptStr ="47396636346f66735853533167396942344f587a3775696b34752b596e70452b3a3a3a4373354a5a5143306b7153467531354c6e6f554a69773d3d";
//  結果 MerID=AAA&MerTradeNo=BBB
$decryptArr = Decrypt($encryptStr, $merKey, $merIV);
print_r($decryptArr);
?>
```
