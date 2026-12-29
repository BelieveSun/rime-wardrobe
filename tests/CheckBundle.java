package org.rimewardrobe.installer;

import java.io.File;
import java.nio.file.Files;

public class CheckBundle {
    public static void main(String[] args) throws Exception {
        File bad = File.createTempFile("wardrobe-test-", ".zip");
        try {
            Files.write(bad.toPath(), new byte[]{80, 75, 3, 4});
            if (BundleCheck.valid(bad)) throw new AssertionError("错误接受损坏的资源包");
        } finally {
            Files.delete(bad.toPath());
        }
        if (BundleCheck.valid(bad)) throw new AssertionError("错误接受不存在的资源包");
        if (args.length > 0 && !BundleCheck.valid(new File(args[0]))) throw new AssertionError("上游包校验失败");
        System.out.println("资源包校验测试通过");
    }
}
