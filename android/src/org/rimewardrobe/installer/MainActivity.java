package org.rimewardrobe.installer;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.DialogInterface;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.text.InputType;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.view.inputmethod.InputMethodInfo;
import android.view.inputmethod.InputMethodManager;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public class MainActivity extends Activity {
    private static final int REQ_STORAGE_PERMISSION = 1001;
    private static final String PREF = "wanxiang_oneclick";
    private static final String KEY_PATH = "rime_dir";
    private static final String GRAM_NAME = "wanxiang-lts-zh-hans.gram";
    private static final String CNB_GRAM_URL =
            "https://cnb.cool/amzxyz/rime-wanxiang/-/releases/download/model/wanxiang-lts-zh-hans.gram";
    private static final String GITHUB_GRAM_URL =
            "https://github.com/amzxyz/RIME-LMDG/releases/download/LTS/wanxiang-lts-zh-hans.gram";

    private final Handler ui = new Handler(Looper.getMainLooper());
    private EditText pathInput;
    private TextView statusView;
    private TextView modelStateView;
    private Button btnInstall;
    private Button btnModel;
    private Button btnOpen;
    private Runnable pendingPermissionAction;
    private volatile boolean busy = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        buildUi();
        SharedPreferences prefs = getSharedPreferences(PREF, MODE_PRIVATE);
        String saved = prefs.getString(KEY_PATH, "");
        pathInput.setText(saved.isEmpty() ? "/storage/emulated/0/rime" : saved);
        String pageText =
                "准备就绪。\n\n" +
                "• 【一键安装 / 更新万象】首次从 GitHub 下载约 31 MB，校验后将万象 v18.4.3 方案、词库、Lua 写入 Rime 目录，并安装：\n" +
                "  - 全拼方案：wanxiang_pro_pinyin（与双拼独立，可长按空格切换）\n" +
                "  - 十一款皮肤：奶糖小队 / 云雾蓝·圆体 / 云雾蓝 / 米白 / 暮蓝 / 星河远山 / 桃花信笺 / 浅海游鱼 / 青瓷 / 宣纸暖砂 / 玄墨金（带自然码韵母提示）\n" +
                "  - 默认 custom 配置（原文件会备份为 .bak）\n\n" +
                "• 请先备份整个用户目录。安装会覆盖同名方案及皮肤，并合并方案列表。仅首次备份方案列表。\n\n" +
                "• 安装完成后请打开同文输入法点一次【部署】，之后在主题里选新皮肤即可。";
        statusView.setText(pageText);
        refreshModelState();
    }

    @Override
    public void onRequestPermissionsResult(
            int requestCode,
            String[] permissions,
            int[] grantResults
    ) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == REQ_STORAGE_PERMISSION
                && grantResults.length > 0
                && grantResults[0] == PackageManager.PERMISSION_GRANTED
                && pendingPermissionAction != null
                && !busy) {
            Runnable action = pendingPermissionAction;
            pendingPermissionAction = null;
            action.run();
        }
    }

    @Override
    protected void onResume() {
        super.onResume();
        Runnable action = pendingPermissionAction;
        if (action != null && hasStoragePermission()) {
            pendingPermissionAction = null;
            action.run();
        }
        if (!busy) {
            refreshModelState();
        }
    }

    private int dp(int v) {
        return (int) TypedValue.applyDimension(
                TypedValue.COMPLEX_UNIT_DIP,
                v,
                getResources().getDisplayMetrics()
        );
    }

    private GradientDrawable rounded(int color, int radiusDp, int strokeColor, int strokeDp) {
        GradientDrawable g = new GradientDrawable();
        g.setColor(color);
        g.setCornerRadius(dp(radiusDp));
        if (strokeDp > 0) {
            g.setStroke(dp(strokeDp), strokeColor);
        }
        return g;
    }

    private Button makeButton(String text, int bg, int fg) {
        Button b = new Button(this);
        b.setText(text);
        b.setTextColor(fg);
        b.setTextSize(16);
        b.setAllCaps(false);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setBackground(rounded(bg, 12, 0, 0));
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                dp(52)
        );
        lp.topMargin = dp(10);
        b.setLayoutParams(lp);
        return b;
    }

    private void buildUi() {
        ScrollView scroll = new ScrollView(this);
        scroll.setBackgroundColor(0xFFF3F7F5);
        scroll.setFillViewport(true);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(20), dp(24), dp(20), dp(24));
        scroll.addView(root);

        TextView title = new TextView(this);
        title.setText("万象衣橱 · 社区版");
        title.setTextColor(0xFF1F3B35);
        title.setTextSize(26);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        root.addView(title);

        TextView subtitle = new TextView(this);
        subtitle.setText("同文输入法 Trime · 万象 v18.4.3 · 自然码双拼 + 全拼 + 十一款皮肤");
        subtitle.setTextColor(0xFF5F7F76);
        subtitle.setTextSize(13);
        LinearLayout.LayoutParams subLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
        );
        subLp.topMargin = dp(4);
        subLp.bottomMargin = dp(16);
        subtitle.setLayoutParams(subLp);
        root.addView(subtitle);

        TextView pathLabel = new TextView(this);
        pathLabel.setText("Rime 用户目录（默认 /rime，可修改）");
        pathLabel.setTextColor(0xFF5F7F76);
        pathLabel.setTextSize(13);
        root.addView(pathLabel);

        pathInput = new EditText(this);
        pathInput.setSingleLine(true);
        pathInput.setInputType(InputType.TYPE_CLASS_TEXT);
        pathInput.setTextSize(14);
        pathInput.setTextColor(0xFF1F3B35);
        pathInput.setBackground(rounded(0xFFFFFFFF, 10, 0xFFD3E2DB, 1));
        pathInput.setPadding(dp(12), dp(10), dp(12), dp(10));
        LinearLayout.LayoutParams pathLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
        );
        pathLp.topMargin = dp(6);
        pathLp.bottomMargin = dp(12);
        pathInput.setLayoutParams(pathLp);
        root.addView(pathInput);

        statusView = new TextView(this);
        statusView.setTextColor(0xFF2B3E39);
        statusView.setTextSize(13.5f);
        statusView.setLineSpacing(dp(3), 1.08f);
        statusView.setBackground(rounded(0xFFFFFFFF, 14, 0xFFD3E2DB, 1));
        statusView.setPadding(dp(14), dp(14), dp(14), dp(14));
        root.addView(statusView);

        modelStateView = new TextView(this);
        modelStateView.setTextColor(0xFF5F7F76);
        modelStateView.setTextSize(13);
        LinearLayout.LayoutParams msLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
        );
        msLp.topMargin = dp(10);
        msLp.bottomMargin = dp(4);
        modelStateView.setLayoutParams(msLp);
        root.addView(modelStateView);

        btnInstall = makeButton("一键安装 / 更新万象（v18.4.3）", 0xFF2E7D6E, 0xFFFFFFFF);
        btnInstall.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                runWithStoragePermission(new Runnable() {
                    @Override
                    public void run() {
                        startInstall();
                    }
                });
            }
        });
        root.addView(btnInstall);

        btnModel = makeButton("下载更新语法模型（约 384 MB，需联网）", 0xFFC96F52, 0xFFFFFFFF);
        btnModel.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                runWithStoragePermission(new Runnable() {
                    @Override
                    public void run() {
                        startModelDownload();
                    }
                });
            }
        });
        root.addView(btnModel);

        btnOpen = makeButton("打开同文输入法（去部署）", 0xFFE1D4C1, 0xFF3B3128);
        btnOpen.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                openTrime();
            }
        });
        root.addView(btnOpen);
        Button licenses = makeButton("社区项目与开源许可", 0xFFE1D4C1, 0xFF3B3128);
        licenses.setOnClickListener(v -> {
            try {
                StringBuilder all = new StringBuilder();
                for (String file : new String[]{"NOTICE.md", "Comfortaa-OFL.txt", "CC-BY-4.0.txt", "LICENSE"}) {
                    try (InputStream stream = getAssets().open(file);
                         java.io.BufferedReader reader = new java.io.BufferedReader(
                             new java.io.InputStreamReader(stream, StandardCharsets.UTF_8))) {
                        String line;
                        while ((line = reader.readLine()) != null) all.append(line).append('\n');
                    }
                }
                new AlertDialog.Builder(this).setTitle("开源许可").setMessage(all)
                    .setPositiveButton("关闭", null).show();
            } catch (IOException e) {
                toast(e.getMessage());
            }
        });
        root.addView(licenses);

        TextView footer = new TextView(this);
        footer.setText("说明：Trime 新版存储可能默认使用内部目录；若实际目录不是 /rime，请在 Trime 设置里改为外部目录 /rime，或把上面的路径改成实际目录后重试。\n" +
                "长按空格 = 在「万象双拼PRO」和「万象全拼PRO」之间切换。");
        footer.setTextColor(0xFF7D9891);
        footer.setTextSize(12);
        footer.setLineSpacing(dp(2), 1.08f);
        LinearLayout.LayoutParams fLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
        );
        fLp.topMargin = dp(14);
        footer.setLayoutParams(fLp);
        root.addView(footer);

        setContentView(scroll);
    }

    private boolean hasStoragePermission() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            return Environment.isExternalStorageManager();
        }
        return checkSelfPermission(android.Manifest.permission.WRITE_EXTERNAL_STORAGE)
                == PackageManager.PERMISSION_GRANTED;
    }

    private void runWithStoragePermission(Runnable action) {
        if (hasStoragePermission()) {
            action.run();
            return;
        }
        pendingPermissionAction = action;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            try {
                Intent intent = new Intent(
                        Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION,
                        Uri.parse("package:" + getPackageName())
                );
                startActivity(intent);
            } catch (Exception e) {
                try {
                    startActivity(new Intent(Settings.ACTION_MANAGE_ALL_FILES_ACCESS_PERMISSION));
                } catch (Exception e2) {
                    toast("无法打开存储权限设置");
                }
            }
        } else {
            requestPermissions(
                    new String[]{android.Manifest.permission.WRITE_EXTERNAL_STORAGE},
                    REQ_STORAGE_PERMISSION
            );
        }
    }

    private void toast(final String msg) {
        ui.post(new Runnable() {
            @Override
            public void run() {
                Toast.makeText(MainActivity.this, msg, Toast.LENGTH_LONG).show();
            }
        });
    }

    private void postStatus(final String text) {
        ui.post(new Runnable() {
            @Override
            public void run() {
                statusView.setText(text);
            }
        });
    }

    private void setBusy(final boolean value) {
        busy = value;
        ui.post(new Runnable() {
            @Override
            public void run() {
                btnInstall.setEnabled(!value);
                btnModel.setEnabled(!value);
                btnOpen.setEnabled(!value);
                btnInstall.setAlpha(value ? 0.5f : 1f);
                btnModel.setAlpha(value ? 0.5f : 1f);
                btnOpen.setAlpha(value ? 0.5f : 1f);
            }
        });
    }

    private File currentRimeDir() {
        String p = pathInput.getText().toString().trim();
        if (p.isEmpty()) p = "/storage/emulated/0/rime";
        return new File(p);
    }

    private void savePath() {
        getSharedPreferences(PREF, MODE_PRIVATE)
                .edit()
                .putString(KEY_PATH, pathInput.getText().toString().trim())
                .apply();
    }

    private void refreshModelState() {
        File dir = currentRimeDir();
        File gram = new File(dir, GRAM_NAME);
        if (gram.isFile()) {
            long mb = gram.length() / (1024 * 1024);
            modelStateView.setText("当前语法模型：" + GRAM_NAME + "（" + mb + " MB）");
        } else if (dir.isDirectory()) {
            modelStateView.setText("未检测到语法模型 " + GRAM_NAME + "，建议点击下方按钮下载更新。");
        } else {
            modelStateView.setText("目录尚未创建，安装时会自动创建。");
        }
    }

    private void startInstall() {
        if (busy) return;
        final File rime = currentRimeDir();
        savePath();
        setBusy(true);
        postStatus("正在准备安装…");
        new Thread(new Runnable() {
            @Override
            public void run() {
                StringBuilder log = new StringBuilder();
                boolean ok = true;
                try {
                    installAll(rime, log);
                } catch (Exception e) {
                    ok = false;
                    log.append("\n❌ 失败：").append(e.getMessage() == null ? e.toString() : e.getMessage());
                }
                final boolean success = ok;
                final String finalText = log.toString();
                ui.post(new Runnable() {
                    @Override
                    public void run() {
                        setBusy(false);
                        statusView.setText(finalText);
                        refreshModelState();
                        if (success) {
                            tryBroadcastDeploy();
                            showDoneDialog(rime.getAbsolutePath());
                        }
                    }
                });
            }
        }).start();
    }

    private void installAll(File rime, StringBuilder log) throws IOException {
        if (!rime.exists() && !rime.mkdirs()) {
            throw new IOException("无法创建 Rime 目录：" + rime.getAbsolutePath() + "（请确认已授予“所有文件访问权限”，或修改目录为实际使用的 Rime 目录）");
        }
        if (!rime.isDirectory()) {
            throw new IOException("路径不是目录：" + rime.getAbsolutePath());
        }
        if (!rime.canWrite()) {
            throw new IOException("目录不可写：" + rime.getAbsolutePath());
        }
        File bundle = new File(getCacheDir(), "wanxiang-18.4.3.zip");
        if (!BundleCheck.valid(bundle)) {
            postStatus("正在下载万象方案…");
            downloadFile(BundleCheck.URL, bundle, log);
            if (!BundleCheck.valid(bundle)) {
                bundle.delete();
                throw new IOException("万象资源校验未通过，未安装。");
            }
        }

        postStatus("正在解压万象 v18.4.3 方案 / 词库 / Lua…");
        int count = extractWanxiangZip(rime, bundle);
        log.append("✓ 万象 v18.4.3 已写入（").append(count).append(" 个文件，保留用户自定义/词库/模型）\n");

        postStatus("正在安装全拼方案、方案列表与十一款皮肤…");
        copyAsset("wanxiang_reverse_zrm.schema.yaml", new File(rime, "wanxiang_reverse_zrm.schema.yaml"));
        copyAsset("wanxiang_reverse_pinyin.schema.yaml", new File(rime, "wanxiang_reverse_pinyin.schema.yaml"));
        copyAsset("wanxiang_pro_pinyin.schema.yaml", new File(rime, "wanxiang_pro_pinyin.schema.yaml"));
        copyAsset("wanxiang_pro.schema.yaml", new File(rime, "wanxiang_pro.schema.yaml"));
        log.append("✓ 已安装双拼和全拼，长按空格切换时拆字反查同步切换\n");

        ensureDefaultCustom(rime, log);

        File custom = new File(rime, "wanxiang_pro.custom.yaml");
        if (!custom.exists()) {
            copyAsset("wanxiang_pro.custom.yaml", custom);
            log.append("✓ 已写入 wanxiang_pro.custom.yaml（自然码 + 直接辅助 + 6 候选 + 显示名万象双拼PRO）\n");
        } else {
            String text = readText(custom);
            if (!text.contains("schema/name:")) {
                String injected = injectSchemaName(text);
                if (injected != null && !injected.equals(text)) {
                    backupFile(custom);
                    writeText(custom, injected);
                    log.append("✓ 已在现有 wanxiang_pro.custom.yaml 中补充方案显示名（备份为 .bak，保留原配置）\n");
                } else {
                    log.append("• 现有 wanxiang_pro.custom.yaml 保持不动（未找到 patch 节点）\n");
                }
            } else {
                log.append("• 现有 wanxiang_pro.custom.yaml 已有 schema/name，保持不变\n");
            }
        }

        String[][] skins = {
                {"wx_luna.png", "backgrounds/wx_luna.png"},
                {"CloudMistRound.ttf", "fonts/CloudMistRound.ttf"},
                {"Comfortaa-OFL.txt", "fonts/Comfortaa-OFL.txt"},
                {"biscuit_dog.png", "backgrounds/biscuit_dog.png"},
                {"biscuit_bun.png", "backgrounds/biscuit_bun.png"},
                {"biscuit_friends.png", "backgrounds/biscuit_friends.png"},
                {"biscuit_pup.png", "backgrounds/biscuit_pup.png"},
                {"skin_biscuit.trime.yaml", "奶糖小队.trime.yaml"},
                {"skin_round.trime.yaml", "云雾蓝·圆体.trime.yaml"},
                {"skin_mist.trime.yaml", "云雾蓝.trime.yaml"},
                {"skin_linen.trime.yaml", "米白.trime.yaml"},
                {"skin_slate.trime.yaml", "暮蓝.trime.yaml"},
                {"skin_luna.trime.yaml", "星河远山.trime.yaml"},
                {"wx_bloom.png", "backgrounds/wx_bloom.png"},
                {"skin_bloom.trime.yaml", "桃花信笺.trime.yaml"},
                {"wx_tide.png", "backgrounds/wx_tide.png"},
                {"skin_tide.trime.yaml", "浅海游鱼.trime.yaml"},
                {"skin_qingci.trime.yaml", "青瓷.trime.yaml"},
                {"skin_xuanzhi.trime.yaml", "宣纸暖砂.trime.yaml"},
                {"skin_xuanmo.trime.yaml", "玄墨金.trime.yaml"},
        };
        for (String[] pair : skins) {
            copyAsset(pair[0], new File(rime, pair[1]));
        }
        log.append("✓ 已更新十一款皮肤：奶糖小队 / 云雾蓝·圆体 / 云雾蓝 / 米白 / 暮蓝 / 星河远山 / 桃花信笺 / 浅海游鱼 / 青瓷 / 宣纸暖砂 / 玄墨金（含自然码韵母提示、长按空格切换）\n");

        ensureExcludeFile(rime, log);
        File gram = new File(rime, GRAM_NAME);
        if (gram.isFile()) {
            log.append("• 语法模型已存在（").append(gram.length() / (1024 * 1024)).append(" MB）；如需更新到最新可点下方按钮\n");
        } else {
            log.append("⚠ 未检测到语法模型 ").append(GRAM_NAME)
                    .append("，请点下方【下载更新语法模型】按钮（约 384 MB，需联网）\n");
        }
        log.append("\n✅ 文件写入完成。请在 Trime 中点一次【部署】。\n");
    }

    private String injectSchemaName(String text) {
        String[] lines = text.split("\n", -1);
        StringBuilder sb = new StringBuilder();
        boolean inserted = false;
        for (int i = 0; i < lines.length; i++) {
            String line = lines[i];
            sb.append(line);
            if (i < lines.length - 1) sb.append("\n");
            if (!inserted && line.matches("^patch:\\s*$")) {
                sb.append("  schema/name: 万象双拼PRO  # 一键安装写入：区分双拼/全拼方案名\n");
                inserted = true;
            }
        }
        return inserted ? sb.toString() : null;
    }

    /**
     * 保留原有方案列表，将 wanxiang_pro + wanxiang_pro_pinyin 加入其中，
     * 并把 wanxiang_english / wanxiang_reverse 补回可选列表。
     * 同时从 .bak 中恢复被旧版安装器覆盖掉的方案。
     */
    private void ensureDefaultCustom(File rime, StringBuilder log) throws IOException {
        File cur = new File(rime, "default.custom.yaml");
        File bak = new File(rime, "default.custom.yaml.bak");
        LinkedHashSet<String> schemes = new LinkedHashSet<>();
        schemes.add("wanxiang_pro");
        schemes.add("wanxiang_pro_pinyin");
        // 先读旧备份（v1.0 覆盖前的原文件），再读当前文件
        for (File f : new File[]{bak, cur}) {
            if (f.isFile()) {
                for (String id : extractSchemaIds(readText(f))) schemes.add(id);
            }
        }
        String[] extra = {"wanxiang_english", "wanxiang_reverse"};
        for (String id : extra) {
            if (new File(rime, id + ".schema.yaml").isFile()) schemes.add(id);
        }
        // 主方案固定放最前面
        LinkedHashSet<String> ordered = new LinkedHashSet<>();
        ordered.add("wanxiang_pro");
        ordered.add("wanxiang_pro_pinyin");
        for (String id : schemes) {
            if (!ordered.contains(id)) ordered.add(id);
        }
        String old = cur.isFile() ? readText(cur) : null;
        String result = old == null ? buildDefaultCustom(ordered) : replaceSchemaList(old, ordered);
        if (result == null) throw new IOException("无法识别已有方案列表，原文件保留，请手动合并。");
        if (old != null && result.equals(old)) {
            log.append("✓ default.custom.yaml 方案列表已完整（").append(joinSchemes(ordered)).append("）\n");
            return;
        }
        if (old != null && !bak.exists()) {
            // 保留旧版备份不被覆盖；仅首次备份
            backupFile(cur);
        }
        writeText(cur, result);
        log.append("✓ 已更新 default.custom.yaml（保留/恢复方案：")
                .append(joinSchemes(ordered)).append("）\n");
    }

    private String joinSchemes(LinkedHashSet<String> schemes) {
        StringBuilder sb = new StringBuilder();
        for (String s : schemes) {
            if (sb.length() > 0) sb.append(", ");
            sb.append(s);
        }
        return sb.toString();
    }

    private List<String> extractSchemaIds(String text) {
        List<String> ids = new ArrayList<>();
        Matcher m = Pattern.compile("(?m)^\\s*-\\s*schema:\\s*[\"']?([A-Za-z0-9_]+)").matcher(text);
        while (m.find()) {
            ids.add(m.group(1));
        }
        return ids;
    }

    private String buildDefaultCustom(LinkedHashSet<String> schemes) {
        StringBuilder sb = new StringBuilder();
        sb.append("patch:\n  schema_list:\n");
        for (String id : schemes) sb.append("    - schema: ").append(id).append("\n");
        return sb.toString();
    }

    /** 只替换/插入 schema_list，保留 default.custom.yaml 中其他配置。 */
    private String replaceSchemaList(String old, LinkedHashSet<String> schemes) {
        String nl = old.contains("\r\n") ? "\r\n" : "\n";
        String[] lines = old.split("\\r?\\n", -1);
        int patchIdx = -1;
        int listIdx = -1;
        String listIndent = "  ";
        for (int i = 0; i < lines.length; i++) {
            if (lines[i].matches("^patch:\\s*(#.*)?$")) {
                patchIdx = i;
            }
            Matcher m = Pattern.compile("^(\\s*)schema_list:\\s*(#.*)?$").matcher(lines[i]);
            if (m.matches()) {
                listIdx = i;
                listIndent = m.group(1);
                break;
            }
        }
        StringBuilder list = new StringBuilder();
        for (String id : schemes) {
            list.append(listIndent).append("  - schema: ").append(id).append(nl);
        }
        if (listIdx >= 0) {
            int end = listIdx + 1;
            String itemPattern = "^" + Pattern.quote(listIndent) + "\\s+-\\s";
            while (end < lines.length) {
                String l = lines[end];
                if (l.matches(itemPattern + ".*") || l.trim().isEmpty() || l.trim().startsWith("#")) {
                    end++;
                } else {
                    break;
                }
            }
            StringBuilder out = new StringBuilder();
            for (int i = 0; i <= listIdx; i++) out.append(lines[i]).append(nl);
            out.append(list);
            for (int i = end; i < lines.length; i++) {
                out.append(lines[i]);
                if (i < lines.length - 1) out.append(nl);
            }
            return out.toString();
        }
        if (patchIdx >= 0) {
            StringBuilder out = new StringBuilder();
            for (int i = 0; i < lines.length; i++) {
                out.append(lines[i]);
                if (i == patchIdx) {
                    out.append(nl).append("  schema_list:");
                    for (String id : schemes) out.append(nl).append("    - schema: ").append(id);
                }
                out.append(nl);
            }
            return out.toString();
        }
        return null;
    }

    private void ensureExcludeFile(File rime, StringBuilder log) throws IOException {
        File customDir = new File(rime, "custom");
        if (!customDir.exists()) customDir.mkdirs();
        File exclude = new File(customDir, "user_exclude_file.txt");
        if (!exclude.exists()) {
            writeText(
                    exclude,
                    "#### 以下内容请不要改动，除非你知道自己在做什么 ####\n" +
                    "# 排除文件本身\n" +
                    "custom/user_exclude_file.txt\n" +
                    "# 用户数据库与 custom 文件\n" +
                    "*.userdb\n" +
                    "*.custom.yaml\n" +
                    "# 部署信息\n" +
                    "installation.yaml\n" +
                    "user.yaml\n" +
                    "# 自定义短语\n" +
                    "custom_phrase.txt\n" +
                    "#### 以上内容请不要改动，除非你知道自己在做什么 ####\n" +
                    "########### 这行以下写入你的自定义排除项 ###########\n" +
                    "\n" +
                    "# 一键安装添加的保护（万象更新脚本会保留这些文件）\n" +
                    "*.trime.yaml\n" +
                    "wanxiang_pro_pinyin.schema.yaml\n" +
                    "wanxiang_pro.schema.yaml\n" +
                    "wanxiang_reverse_zrm.schema.yaml\n" +
                    "wanxiang_reverse_pinyin.schema.yaml\n"
            );
            log.append("✓ 已创建 custom/user_exclude_file.txt（保护皮肤与全拼方案）\n");
        } else {
            String old = readText(exclude);
            StringBuilder add = new StringBuilder();
            if (!old.contains("*.trime.yaml")) add.append("\n*.trime.yaml\n");
            if (!old.contains("wanxiang_pro_pinyin.schema.yaml")) {
                add.append("\nwanxiang_pro_pinyin.schema.yaml\n");
            }
            if (!old.contains("wanxiang_pro.schema.yaml")) {
                add.append("\nwanxiang_pro.schema.yaml\n");
            }
            if (!old.contains("wanxiang_reverse_zrm.schema.yaml")) add.append("\nwanxiang_reverse_zrm.schema.yaml\n");
            if (!old.contains("wanxiang_reverse_pinyin.schema.yaml")) add.append("\nwanxiang_reverse_pinyin.schema.yaml\n");
            if (add.length() > 0) {
                writeText(exclude, old.endsWith("\n") ? old + add : old + "\n" + add);
                log.append("✓ 已更新 custom/user_exclude_file.txt（补充皮肤与全拼方案保护项）\n");
            }
        }
    }

    private int extractWanxiangZip(File rime, File bundle) throws IOException {
        int count = 0;
        String rootCanonical = rime.getCanonicalPath();
        InputStream raw = new FileInputStream(bundle);
        ZipInputStream zis = new ZipInputStream(new BufferedInputStream(raw), StandardCharsets.UTF_8);
        byte[] buf = new byte[64 * 1024];
        try {
            ZipEntry entry;
            while ((entry = zis.getNextEntry()) != null) {
                String name = entry.getName().replace('\\', '/');
                if (name.startsWith("/") || name.contains("../")) {
                    throw new IOException("压缩包中存在非法路径：" + name);
                }
                File dest = new File(rime, name);
                String destCanonical = dest.getCanonicalPath();
                if (!destCanonical.equals(rootCanonical)
                        && !destCanonical.startsWith(rootCanonical + File.separator)) {
                    throw new IOException("非法目标路径：" + name);
                }
                if (entry.isDirectory()) {
                    if (!dest.exists()) dest.mkdirs();
                    continue;
                }
                if (isProtectedEntry(name, dest)) {
                    continue;
                }
                File parent = dest.getParentFile();
                if (parent != null && !parent.exists()) parent.mkdirs();
                try (OutputStream out = new BufferedOutputStream(new FileOutputStream(dest))) {
                    int n;
                    while ((n = zis.read(buf)) > 0) {
                        out.write(buf, 0, n);
                    }
                }
                count++;
            }
        } finally {
            zis.close();
            raw.close();
        }
        if (count < 20) {
            throw new IOException("万象压缩包解压异常（仅写入 " + count + " 个文件）");
        }
        return count;
    }

    private boolean isProtectedEntry(String name, File dest) {
        String n = name.replace('\\', '/');
        if (n.startsWith("sync/") || n.equals("sync")) return true;
        if (n.contains(".userdb/") || n.endsWith(".userdb")) return true;
        boolean topLevel = n.indexOf('/') < 0;
        if (topLevel) {
            if (n.endsWith(".custom.yaml") && dest.exists()) return true;
            if (n.endsWith(".trime.yaml") && dest.exists()) return true;
            if ((n.equals("installation.yaml")
                    || n.equals("user.yaml")
                    || n.equals("custom_phrase.txt")
                    || n.equals(GRAM_NAME))
                    && dest.exists()) {
                return true;
            }
        }
        if (n.equals("custom/user_exclude_file.txt") && dest.exists()) return true;
        return n.equals("wanxiang_pro.custom.yaml") && dest.exists();
    }

    private void backupFile(File f) throws IOException {
        if (!f.isFile()) return;
        File bak = new File(f.getParentFile(), f.getName() + ".bak");
        copyFile(f, bak);
    }

    private void copyFile(File src, File dst) throws IOException {
        try (InputStream in = new BufferedInputStream(new FileInputStream(src));
             OutputStream out = new BufferedOutputStream(new FileOutputStream(dst))) {
            byte[] buf = new byte[64 * 1024];
            int n;
            while ((n = in.read(buf)) > 0) {
                out.write(buf, 0, n);
            }
        }
    }

    private void copyAsset(String assetName, File dest) throws IOException {
        File parent = dest.getParentFile();
        if (parent != null && !parent.exists()) parent.mkdirs();
        try (InputStream in = getAssets().open(assetName);
             OutputStream out = new BufferedOutputStream(new FileOutputStream(dest))) {
            byte[] buf = new byte[64 * 1024];
            int n;
            while ((n = in.read(buf)) > 0) {
                out.write(buf, 0, n);
            }
        }
    }

    private String readText(File f) throws IOException {
        try (InputStream in = new FileInputStream(f)) {
            ByteArrayOutputStream bos = new ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) bos.write(buf, 0, n);
            return new String(bos.toByteArray(), StandardCharsets.UTF_8);
        }
    }

    private void writeText(File f, String text) throws IOException {
        try (OutputStream out = new FileOutputStream(f)) {
            out.write(text.getBytes(StandardCharsets.UTF_8));
        }
    }

    private void showDoneDialog(final String path) {
        new AlertDialog.Builder(this)
                .setTitle("✅ 万象一键安装完成")
                .setMessage(
                        "已写入目录：\n" + path + "\n\n" +
                        "接下来只需：\n" +
                        "1. 打开同文输入法 Trime\n" +
                        "2. 点一下【部署 / 重新部署】\n" +
                        "3. 在主题里选择：奶糖小队 / 云雾蓝·圆体 / 云雾蓝 / 米白 / 暮蓝 / 星河远山 / 桃花信笺 / 浅海游鱼 / 青瓷 / 宣纸暖砂 / 玄墨金\n" +
                        "4. 中文状态长按空格：万象双拼PRO ↔ 万象全拼PRO\n\n" +
                        "双拼时字母键下方显示自然码韵母；全拼时自动隐藏韵母。\n反查「煜」：双拼用 `horili，全拼用 `huorili。\n" +
                        "若提示缺语法模型，请回安装器点“下载更新语法模型”。"
                )
                .setPositiveButton("打开同文输入法", new DialogInterface.OnClickListener() {
                    @Override
                    public void onClick(DialogInterface d, int w) {
                        openTrime();
                    }
                })
                .setNegativeButton("好的", null)
                .show();
    }

    private void tryBroadcastDeploy() {
        String[] actions = {"com.osfans.trime.action.DEPLOY", "com.osfans.trime.deploy"};
        for (String action : actions) {
            try {
                Intent intent = new Intent(action);
                intent.setPackage("com.osfans.trime");
                sendBroadcast(intent);
            } catch (Exception ignored) {
            }
        }
    }

    private void openTrime() {
        LinkedHashSet<String> packages = new LinkedHashSet<>();
        packages.add("com.osfans.trime");
        packages.add("com.osfans.trime.debug");
        packages.add("com.osfans.trime.dev");
        try {
            InputMethodManager imm =
                    (InputMethodManager) getSystemService(INPUT_METHOD_SERVICE);
            if (imm != null) {
                for (InputMethodInfo info : imm.getEnabledInputMethodList()) {
                    String pkg = info.getPackageName();
                    if (pkg != null && (pkg.contains("osfans") || pkg.contains("trime"))) {
                        packages.add(pkg);
                    }
                }
            }
        } catch (Exception ignored) {
        }
        for (String pkg : packages) {
            try {
                Intent intent = getPackageManager().getLaunchIntentForPackage(pkg);
                if (intent != null) {
                    intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                    startActivity(intent);
                    return;
                }
            } catch (Exception ignored) {
            }
        }
        // 最后尝试通过 Launcher intent 交给系统解析
        try {
            Intent launch = new Intent(Intent.ACTION_MAIN);
            launch.addCategory(Intent.CATEGORY_LAUNCHER);
            launch.setPackage("com.osfans.trime");
            launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            startActivity(launch);
            return;
        } catch (Exception ignored) {
        }
        toast("未找到同文输入法（com.osfans.trime）。请确认已安装，或手动从桌面打开同文。");
    }

    private void startModelDownload() {
        if (busy) return;
        final File rime = currentRimeDir();
        savePath();
        if (!rime.exists() && !rime.mkdirs()) {
            toast("无法创建目录：" + rime.getAbsolutePath());
            return;
        }
        setBusy(true);
        final String[] urls = {CNB_GRAM_URL, GITHUB_GRAM_URL};
        new Thread(new Runnable() {
            @Override
            public void run() {
                StringBuilder log = new StringBuilder();
                boolean ok = false;
                File tmp = new File(rime, GRAM_NAME + ".download");
                for (int i = 0; i < urls.length && !ok; i++) {
                    try {
                        log.append("下载语法模型（源 ").append(i + 1).append("/").append(urls.length).append("）…\n");
                        postStatus(log.toString());
                        downloadFile(urls[i], tmp, log);
                        File target = new File(rime, GRAM_NAME);
                        if (target.exists()) target.delete();
                        if (!tmp.renameTo(target)) {
                            copyFile(tmp, target);
                            tmp.delete();
                        }
                        log.append("✅ 语法模型已更新：").append(target.length() / (1024 * 1024)).append(" MB\n");
                        log.append("请打开同文输入法点一次【部署】使其生效。\n");
                        ok = true;
                    } catch (Exception e) {
                        log.append("源 ").append(i + 1).append(" 失败：").append(e.getMessage()).append("\n");
                        tmp.delete();
                    }
                }
                if (!ok) {
                    log.append("\n❌ 语法模型下载失败，请检查网络后重试。\n");
                }
                final boolean success = ok;
                final String finalText = log.toString();
                ui.post(new Runnable() {
                    @Override
                    public void run() {
                        setBusy(false);
                        statusView.setText(finalText);
                        refreshModelState();
                        if (success) {
                            tryBroadcastDeploy();
                            new AlertDialog.Builder(MainActivity.this)
                                    .setTitle("语法模型更新完成")
                                    .setMessage("请打开同文输入法，点一下【部署】使其生效。")
                                    .setPositiveButton("打开同文输入法", new DialogInterface.OnClickListener() {
                                        @Override
                                        public void onClick(DialogInterface d, int w) {
                                            openTrime();
                                        }
                                    })
                                    .setNegativeButton("好的", null)
                                    .show();
                        }
                    }
                });
            }
        }).start();
    }

    private void downloadFile(String url, File dest, StringBuilder log) throws IOException {
        HttpURLConnection conn = openFollowingRedirects(url);
        long total = conn.getHeaderFieldLong("Content-Length", -1L);
        long downloaded = 0;
        long lastPosted = 0;
        byte[] buf = new byte[128 * 1024];
        try (InputStream in = new BufferedInputStream(conn.getInputStream());
             OutputStream out = new BufferedOutputStream(new FileOutputStream(dest))) {
            int n;
            while ((n = in.read(buf)) > 0) {
                out.write(buf, 0, n);
                downloaded += n;
                long now = System.currentTimeMillis();
                if (now - lastPosted > 500) {
                    lastPosted = now;
                    long dlMb = downloaded / (1024 * 1024);
                    String p = total > 0
                            ? dlMb + " / " + (total / (1024 * 1024)) + " MB"
                            : dlMb + " MB";
                    postStatus(log + "\n下载中… " + p);
                }
            }
        } finally {
            conn.disconnect();
        }
        if (!BundleCheck.URL.equals(url) && downloaded < 100L * 1024 * 1024) {
            throw new IOException("下载文件过小（" + downloaded + " 字节），可能网络不完整");
        }
    }

    private HttpURLConnection openFollowingRedirects(String urlText) throws IOException {
        String current = urlText;
        for (int i = 0; i < 8; i++) {
            URL url = new URL(current);
            if (!"https".equalsIgnoreCase(url.getProtocol())) throw new IOException("仅接受 HTTPS 下载");
            HttpURLConnection conn = (HttpURLConnection) url.openConnection();
            conn.setConnectTimeout(20000);
            conn.setReadTimeout(60000);
            conn.setInstanceFollowRedirects(false);
            conn.setRequestProperty("User-Agent", "WanxiangOneClick/1.0 (Android)");
            int code = conn.getResponseCode();
            if (code == 301 || code == 302 || code == 303 || code == 307 || code == 308) {
                String location = conn.getHeaderField("Location");
                conn.disconnect();
                if (location == null || location.isEmpty()) {
                    throw new IOException("重定向缺少 Location");
                }
                current = new URL(url, location).toString();
                continue;
            }
            if (code != 200) {
                conn.disconnect();
                throw new IOException("HTTP " + code);
            }
            return conn;
        }
        throw new IOException("重定向次数过多");
    }
}
