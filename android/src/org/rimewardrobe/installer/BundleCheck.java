package org.rimewardrobe.installer;

import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

final class BundleCheck {
    static final String URL = "https://github.com/amzxyz/rime-wanxiang/releases/download/v18.4.3/rime-wanxiang-zrm-fuzhu.zip";
    private static final String SHA256 = "1944b1181fe97b38840ad3f515b6557045a4bafbe5423ad5232a6052726230fe";

    // 压缩包含可执行 Lua，下载和复用缓存时都要在解压前确认版本。
    static boolean valid(File file) throws IOException {
        if (!file.isFile()) return false;
        try (FileInputStream in = new FileInputStream(file)) {
            MessageDigest digest = MessageDigest.getInstance("SHA-256");
            byte[] buffer = new byte[65536];
            int n;
            while ((n = in.read(buffer)) != -1) digest.update(buffer, 0, n);
            StringBuilder hex = new StringBuilder();
            for (byte b : digest.digest()) hex.append(Integer.toHexString((b & 255) | 256).substring(1));
            return SHA256.contentEquals(hex);
        } catch (NoSuchAlgorithmException e) {
            throw new IOException(e);
        }
    }
}
