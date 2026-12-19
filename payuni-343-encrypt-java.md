<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->
> 來源：https://docs.payuni.com.tw/web/#/7/343
> 版本：Java範例 ｜ 擷取日期：2026-12-19

##### 簡要描述
- Java加解密範例

##### 加解密範例

```java
public class PayUniExample {
    public static void main(String[] args) {
        String hashKey = "12345678901234567890123456789012";
        String hashIV = "1234567890123456";
        String encrypt = "MerID=ABC&MerTradeNo=1658198662_93966&TradeAmt=7017&Timestamp=1658198662&ProdDesc=%E5%95%86%E5%93%81%E8%AA%AA%E6%98%8E&UsrMail=a%40presco.ws&ReturnURL=http%3A%2F%2Flapi-epay.presco.com.tw%2Fapi%2Fupp%2Freturn";
        // 加密
        String encryptData = Encrypt(encrypt, hashKey, hashIV);
        System.out.println("EncryptInfo:" + encryptData + "\r\n");
        // EncryptInfo:47396636346f66735853653367396942344f587a3775696b34752b593765564a6e337365625a6176316a72706d7377536938436a41695239773545764f3251784b6257665273715374476b70385232564a4643306d655151764855616c7a7a45764c4b4e5462654c574a536553346d527572413357794379324f59555466494a5977344b6f50432f72733564723853546a516d44396c4744672b5a7132696967337345664e4b6f625759637579737a47715767706d6e76786f3773693139534165485374612b673343594a4e65744a4d6b396b6f6b304c6b716d2f596e64494e4863456f35655a693833494f346b4f307679733346695a48734751454b386a4453494c613955556661774234697770506752306e70673d3d3a3a3a50724e743974526e6332704775547a7a7362494a33413d3d

        // 取hash
        String hashData = GetHash(encryptData, hashKey, hashIV);
        System.out.println("HashData:" + hashData + "\r\n");
        // HashData:5CED70BDE1027F5DB2512C6B0957D698DADA0DBB67F3051C19A0F48C7455E249

        // 解密
        String decryptData = Decrypt(encryptData, hashKey, hashIV);
        System.out.println("DecryptInfo:" + decryptData + "\r\n");
        // DecryptInfo:MerID=ABC&MerTradeNo=1658198662_93966&TradeAmt=7017&Timestamp=1658198662&ProdDesc=%E5%95%86%E5%93%81%E8%AA%AA%E6%98%8E&UsrMail=a%40presco.ws&ReturnURL=http%3A%2F%2Flapi-epay.presco.com.tw%2Fapi%2Fupp%2Freturn
    }

    // 加密
    public static String Encrypt(String text, String key, String iv) {
        try {
            SecretKeySpec secretKeySpec = new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "AES");
            GCMParameterSpec gcmParameterSpec = new GCMParameterSpec(128, iv.getBytes(StandardCharsets.UTF_8));
            Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
            cipher.init(1, secretKeySpec, gcmParameterSpec);
            byte[] encryptedBytes = cipher.doFinal(text.getBytes(StandardCharsets.UTF_8));
            byte[] encryptedInfo = Arrays.copyOfRange(encryptedBytes, 0, encryptedBytes.length - 16);
            byte[] tagInfo = Arrays.copyOfRange(encryptedBytes, encryptedBytes.length - 16, encryptedBytes.length);
            String encodeText = Base64.getEncoder().encodeToString(encryptedInfo);
            String encodeTag = Base64.getEncoder().encodeToString(tagInfo);
            String finalString = encodeText + ":::" + encodeTag;
            byte[] finalBytes = finalString.getBytes(StandardCharsets.UTF_8);
            return bytesToHex(finalBytes);
        } catch (Exception var13) {
            var13.printStackTrace();
            return null;
        }
    }

    // 解密
    public static String Decrypt(String text, String key, String iv) {
        try {
            Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
            SecretKeySpec secretKeySpec = new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "AES");
            GCMParameterSpec gcmParameterSpec = new GCMParameterSpec(128, iv.getBytes(StandardCharsets.UTF_8));
            cipher.init(2, secretKeySpec, gcmParameterSpec);
            byte[] hexToByte = hexStringToByteArray(text);
            String encryptStr = new String(hexToByte, StandardCharsets.UTF_8);
            String encryptInfo = encryptStr.split(":::")[0];
            byte[] encryptInfoBytes = Base64.getDecoder().decode(encryptInfo);
            String tagString = encryptStr.split(":::")[1];
            byte[] tagStringBytes = Base64.getDecoder().decode(tagString);
            byte[] encryptData = new byte[encryptInfoBytes.length + tagStringBytes.length];
            System.arraycopy(encryptInfoBytes, 0, encryptData, 0, encryptInfoBytes.length);
            System.arraycopy(tagStringBytes, 0, encryptData, encryptInfoBytes.length, tagStringBytes.length);
            byte[] decodeInfo = cipher.doFinal(encryptData);
            String decodeInfoString = new String(decodeInfo, StandardCharsets.UTF_8);
            return decodeInfoString;
        } catch (Exception var15) {
            var15.printStackTrace();
            return null;
        }
    }

    private static byte[] hexStringToByteArray(String hex) {
        int len = hex.length();
        byte[] data = new byte[len / 2];

        for (int i = 0; i < len; i += 2) {
            data[i / 2] = (byte) ((Character.digit(hex.charAt(i), 16) << 4) + Character.digit(hex.charAt(i + 1), 16));
        }

        return data;
    }

    private static String bytesToHex(byte[] bytes) {
        StringBuilder sb = new StringBuilder();
        byte[] var5 = bytes;
        int var4 = bytes.length;

        for (int var3 = 0; var3 < var4; ++var3) {
            byte b = var5[var3];
            sb.append(String.format("%02x", b));
        }

        return sb.toString();
    }

    // 取得hash
    public static String GetHash(String data, String key, String iv) {
        String sha256 = encrySha256(key + data + iv);
        return sha256.trim();
    }

    private static String encrySha256(String value) {
        try {
            MessageDigest messageDigest = MessageDigest.getInstance("SHA-256");
            messageDigest.update(value.getBytes());
            byte[] byteBuffer = messageDigest.digest();
            StringBuffer strHexString = new StringBuffer();

            for (int i = 0; i < byteBuffer.length; ++i) {
                String hex = Integer.toHexString(255 & byteBuffer[i]);
                if (hex.length() == 1) {
                    strHexString.append(&#039;0&#039;);
                }

                strHexString.append(hex);
            }

            return strHexString.toString().toUpperCase();
        } catch (Exception var6) {
            return null;
        }
    }
}
```
