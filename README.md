# 青简绿 · 双行中英

给 [青简输入法](https://github.com/qingjian-team/qingjian) 的横排候选栏加一行英文。每个候选词下方显示第一条可用释义，切换高亮时也能同时看见其他词的译文。没有释义的词留空。

![青简 v0.4.1 在 macOS 上的主题预览](preview.png)

## 安装

1. 在仓库中打开 [qingjian-bilingual.zip](qingjian-bilingual.zip)，点击下载原始文件的按钮。无需解压。
2. 打开青简设置，在「外观」中点击「导入主题…」，选择下载的 ZIP 文件。
3. 选择「青简绿 · 双行中英」，将候选布局设为横排，学习语言选英语，使用青简渲染器。

如果手动安装，请将 [theme.json](theme.json) 放到青简数据目录下的 `custom/themes/qingjian-bilingual/`。在 macOS 上，数据目录为 `~/Library/Application Support/Qingjian/`。

## 翻页与显示

主题只调整横排候选栏，沿用青简绿的配色和深色外观。英文来自青简提供的释义，主题本身不联网，也不更改快捷键。已在 macOS 上用青简 v0.4.1 的设置预览验证。

想每页显示 9 个候选，用 `-` 上一页、`=` 下一页（直接按标有 `+` 的键，不按 Shift），可在现有 `config.toml` 的 `[general]` 段中修改以下两项。

```toml
page_size = 9
page_keys = "-="
```

## 来源与许可

基于青简团队的 [青简绿 v0.4.1](https://github.com/qingjian-team/qingjian/blob/v0.4.1/crates/qingjian-render/themes/qingjian/theme.json) 修改。2026-12-21 将横排的单条译文改为按候选词分列显示，并调整了高亮和间距。采用 [GPL-3.0-or-later](LICENSE) 许可。
