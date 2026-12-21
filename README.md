# 青简双行中英 · 横排主题与离线词句包

给 [青简输入法](https://github.com/qingjian-team/qingjian) 的横排候选栏加一行英文。每个候选词下方显示第一条可用释义，切换高亮时也能同时看见其他词的译文。没有释义的词留空。

![深海蓝在青简 v0.4.1 设置中的预览](themes/qj-ink/preview.png)

## 选一套主题

| 主题 | 样式 | 预览 | 下载 |
| --- | --- | --- | --- |
| 深海蓝 | 深色背景、亮蓝高亮、英文居中 | [查看](themes/qj-ink/preview.png) | [ZIP](themes/qj-ink.zip) |
| 桂花乌龙 | 暖白背景、琥珀圆角、宽松间距 | [查看](themes/qj-tea/preview.png) | [ZIP](themes/qj-tea.zip) |
| 薄荷白 | 浅绿背景、紧凑左对齐 | [查看](themes/qj-mist/preview.png) | [ZIP](themes/qj-mist.zip) |
| 青简绿 | 跟随系统切换深浅外观 | [查看](preview.png) | [ZIP](qingjian-bilingual.zip) |

1. 点击上表的 ZIP 链接，下载原始文件，无需解压。也可以下载整个仓库，解压后打开 `themes/index.html` 对比三套新主题。
2. 打开青简设置，在「外观」中点击「导入主题…」，选择下载的 ZIP 文件。
3. 选择已导入的主题，将候选布局设为横排，学习语言选英语，使用青简渲染器。

## 添加短语和整句英文（macOS，可选）

[词句包](phrases.tsv) 收录 2,408 条中文、拼音和英文对照，包含常用表达和按句型组合的例句。可配合任意一套主题使用。仅安装主题 ZIP 不会添加词句。

| 输入拼音 | 中文候选 | 下方英文 |
| --- | --- | --- |
| `haojiubujian` | 好久不见 | Long time no see! |
| `wozailushang` | 我在路上 | I'm on my way. |
| `nimingtianyoukongma` | 你明天有空吗 | Are you free tomorrow? |

下载并解压整个仓库，在仓库目录中用 Python 3 运行以下命令。

```sh
python3 install_phrases.py
```

脚本在 `~/Library/Application Support/Qingjian/` 下备份将要修改的已有文件，向 `custom/dicts/qj-bilingual.tsv` 和 `learning/user-glossary-en.tsv` 添加缺少的词条，已有个人译文优先。安装后把学习语言切到「不显示」，再切回英语以重新加载。卸载时移除新增词库和对应的个人释义，恢复备份前请保留安装后自己添加的内容。

**覆盖范围**　当普通中文候选的完整文字与词条一致时，青简会查表显示英文。不会把输入发到云端，也不会实时翻译任意新句子。青简 v0.4.1 跳过「自定义短语」中的快捷码候选，请用普通拼音测试。可以在 `phrases.tsv` 末尾按「中文、分音节拼音、英文」三列添加新句子，列间使用 Tab，然后重新运行脚本。

## 翻页与显示

四套主题都只调整显示，不更改快捷键。长句英文占用的横向空间更多，屏幕较窄时可减少每页候选数。以上预览由 macOS 版青简 v0.4.1 生成。

想每页显示 9 个候选，用 `-` 上一页、`=` 下一页（直接按标有 `+` 的键，不按 Shift），可在现有 `config.toml` 的 `[general]` 段中修改以下两项。

```toml
page_size = 9
page_keys = "-="
```

## 来源与许可

基于青简团队的 [青简绿 v0.4.1](https://github.com/qingjian-team/qingjian/blob/v0.4.1/crates/qingjian-render/themes/qingjian/theme.json) 修改。2026-12-21 将横排的单条译文改为按候选词分列显示，并调整了高亮和间距。采用 [GPL-3.0-or-later](LICENSE) 许可。
