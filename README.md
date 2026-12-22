# <img src="assets/icon.png" width="40" height="40" align="absmiddle" alt="DirDeck 图标"> 重新定义 Mac 文件管理 <sup><sub>简体中文 · [English](README.en.md)</sub></sup>

DirDeck 是一款 Mac 文件管理工具。把项目和交付目录并排打开，按空格看压缩包里的文档，选几份 PDF 调好顺序再合并。从找文件到清理磁盘，都能在 DirDeck 里完成。

<p>
  <a href="https://apps.apple.com/cn/app/dirdeck/id6794571378?mt=12"><strong>前往 Mac App Store</strong></a> ·
  <a href="https://dirdeck.com/">探索官网</a> ·
  <a href="https://dirdeck.com/benchmarks/">性能实测</a> ·
  <a href="https://dirdeck.com/guide/">使用说明</a> ·
  <a href="https://github.com/fuxiaoai/dirdeck-community/issues/new/choose">反馈与建议</a> ·
  <a href="#wechat">微信用户交流群</a>
</p>
<p><sub>macOS 15 及以上 · 7 天全功能试用 · 无需注册 DirDeck 账号</sub></p>

![DirDeck 工作区：项目、素材与交付目录并排打开，标签页和收藏栏留住常用位置](assets/screenshots/workspaces.webp)

## DirDeck 2.4 有哪些新升级？（商店版与官网版已同步上架）

- **闪电搜索大幅提速且前台零阻塞。** 百万文件精准查找仅 3.2 ms（比 macOS Spotlight 原生检索快约 18 倍），后台同步更新索引时查询仅 1.5 ms，彻底告别转圈等待。
- **全新信息流与瀑布流视图。** 5,000 张图片连续滚动响应 0.62 ms 且零卡顿，内存比传统图标视图省约 33%，刷素材和挑片像刷相册一样顺滑。
- **文件脑图跨目录连线与缩放快捷键。** 支持跨文件夹建立节点连线和简短备注；新增 `⌘=` / `⌘-` / `⌘0` 与滚轮缩放图标和缩略图。
- **大目录 ZIP64 打包与单文件提取。** 256 MB 视频打包仅 0.13 秒（比系统压缩快约 30 倍），大型压缩包免解压 15.3 ms 直开预览或单文件提取。
- **对比 Apple 访达切换快 2–3 倍。** 标签页切换 42.8 ms（访达 127.1 ms），目录前进/后退 143.6 ms（访达 290.2 ms），日常常驻内存约 129 MiB。

[查看 2.4 完整更新日志（26 项升级）→](https://dirdeck.com/changelog/#v2-4) · [查看同机性能实测对比 →](https://dirdeck.com/benchmarks/) · [查看对比 Apple 访达 →](https://dirdeck.com/compare/dirdeck-vs-finder/)

## 从找文件到整理磁盘

[浏览与组织](#browse) · [超级预览](#preview) · [压缩包](#archives) · [闪电搜索](#search) · [文件工具](#tools) · [磁盘清理](#storage) · [桌面整理](#desktop) · [随手取用](#floating)

<sub>下方为真实产品截图；展示功能以所安装版本为准，公开版本信息请查看 App Store 与更新日志。</sub>

<a id="browse"></a>

## 打开再多，也有条理

把参考资料、正在修改的文件和交付目录放进不同标签页，按项目分组、用颜色区分。常用文件和文件夹拖进收藏栏，再按客户或用途建立多层分组。

**要对照，就并排放。** 12 种分屏布局、1–4 个窗格，每栏保留自己的浏览位置，文件可以跨栏拖放。把目录、标签页和布局存成工作区，下次接着用；自动记住调整，或只在手动保存时更新，由你决定。

![多级收藏夹、标签页和并排打开的文件夹](assets/screenshots/nested-bookmarks.webp)

**不记得文件藏在哪一层？** 用「文件夹透视」把各级子文件夹里的文件放在一起筛选。想看清项目结构，就用「文件导图」展开分支，选中文件按空格预览。直接在图里重命名或移动文件，磁盘上的文件也会跟着变。

![文件导图展开项目目录，沿分支查看子文件夹和文件](assets/screenshots/file-mind-map.webp)

<a id="preview"></a>

## 不用打开，就能看到；看到，就能操作

选中文件，按下 **空格**。图片、PDF、Office、Markdown、音视频，100+ 种格式可以预览；文件夹和嵌套压缩包还能逐层展开。看准需要的文件，直接复制、重命名、发送或拖出。

![超级预览：展开文件夹、查看 Markdown，并从预览中发送文件](assets/screenshots/side-folder.webp)

<sub>不同格式的预览能力有所不同，部分格式依赖 macOS 与已安装的预览扩展。</sub>

<a id="archives"></a>

## 压缩包，像文件夹一样管理

收到一整包素材，只要其中一张照片？点进去看，找到就拖出来，不必先解压整包。普通文件也能拖进可写压缩包；包内改名、整理目录或编辑支持的文本后，修改可以直接写回。

![浏览压缩包中的目录与文件，并在包内使用编辑和文件操作](assets/screenshots/archive-browser.webp)

创建 ZIP、7Z 或 TAR，读取与提取 RAR；只需要一部分内容，也能选中后另存为新压缩包。**写入、加密与分卷能力取决于格式和文件状态**，只读格式仍可浏览和提取。

<a id="search"></a>

## 记得一点线索，就能开始找

闪电搜索按文件名、路径和筛选条件查找文件，也支持常用的 Everything 搜索语法。搜到后直接预览、复制、移动或打开，不用先跳回原目录。

![闪电搜索浮窗中的查询条件、类型筛选和文件结果](assets/screenshots/dd-search.webp)

先授权需要搜索的位置并建立索引。外接盘可在设备菜单中加入搜索，查询时保持连接；正文内容搜索逐步返回结果。搜索范围取决于访问授权。[查看搜索与权限说明 →](https://dirdeck.com/support/#faq)

<a id="tools"></a>

## 右键一下，小事当场办好

报名要交 PDF，手里只有几张照片？选中照片，右键就能合成一份。附件太大、页码不对、文件名太乱，也从文件旁边开始处理。

![图片右键工具：裁切、水印、移除背景、格式转换与创建 PDF](assets/screenshots/image-tools.webp)

| 手头的事 | 在 DirDeck 里完成 |
| --- | --- |
| 准备一批图片 | 裁切、旋转、拼接、打码、加水印、移除背景、调整尺寸、压缩和转换格式 |
| 交付几页 PDF | 合并、拆分、提取、旋转、压缩或导出图片 |
| 统一文件名 | 组合替换、前后缀与编号规则，先预览再应用 |
| 换一种文件格式 | 图片、文稿、PDF 与音视频转换，可用格式随文件和 macOS 支持而异 |
| 从常用内容开始 | 用模板新建文档、表格或代码文件，或把剪贴板里的文字、图片直接粘贴成文件 |

| PDF 页面提取 | 批量重命名 |
| --- | --- |
| ![选择需要从 PDF 中单独提取的页面](assets/screenshots/pdf-tools.webp) | ![组合批量重命名规则，逐行对照修改前后的文件名](assets/screenshots/batch-rename.webp) |

<a id="storage"></a>

## 磁盘快满了，先看看空间用在哪

在「空间分析」里点开占用最大的色块，逐层找到目录。切到「空间管理」，按大小、类型或日期筛选文件，也能单独看微信、飞书和部分 AI 工具占了多少空间。

![空间管理展示大文件列表、通讯应用与 AI 工具的空间占用](assets/screenshots/space-management.webp)

清缓存前，展开分类看看具体有哪些文件，再勾选要清理的项目。卸载应用时，可以一起检查关联文件，遇到共用文件会有提示。

| 磁盘清理 | 软件卸载 |
| --- | --- |
| ![按类别检查缓存和日志，勾选要清理的项目](assets/screenshots/disk-cleaner.webp) | ![选中应用后检查关联文件](assets/screenshots/app-uninstaller.webp) |

<a id="desktop"></a>

## 桌面有秩序，文件有位置

截图、文档、图片自动归类，也能给手头的项目划出专门收纳区。授权并开启桌面托管后，直接在桌面搜索、预览和拖放；分组本身不会改变文件位置，需要时再把选中文件收入新文件夹。

![桌面整理：按类别分组文件，在桌面直接预览与使用文件工具](assets/screenshots/desktop-organizer.webp)

<a id="floating"></a>

## 需要的文件，总在手边

DirDeck 运行时，把鼠标移到设好的屏幕边缘，**文件浮窗**就会出现。把下载、素材和项目固定成标签，搜索、空格预览，挑中后直接拖进正在使用的应用。

![文件浮窗：固定常用目录，在当前工作旁边浏览、预览与拖出文件](assets/screenshots/floating-window.webp)

跨窗口收集文件，用**文件中转舱**成组暂存，到目的地再一起拖出。窗格里的**悬浮球**则把前进、后退、压缩或收纳等常用动作放到鼠标附近，按习惯选择和排序。

### 熟悉的 Mac 用法，接着用

导入 Finder 收藏，继续使用已有标签。「最近使用」可以只看文件或文件夹。按需配置右键菜单、文件夹图标、终端和编辑器。通过 macOS 支持的方式连接 SMB、AFP、NFS、WebDAV 与只读 FTP，写入能力取决于协议与服务器权限。

## 从下一份文件开始

**[前往 Mac App Store →](https://apps.apple.com/cn/app/dirdeck/id6794571378?mt=12)**

macOS 15 及以上。首次使用可体验 7 天全部功能，试用本身不自动扣费。到期后可选择年度或终身使用权；年度使用权自动续费，价格与购买条件以 App Store 和购买页面为准。

想让文件夹默认用 DirDeck 打开？在支持的 Mac 上使用 macOS 26 或以上系统，可安装[官网预览版](https://dirdeck.com/direct/)，沿用同一台 Mac 上有效的商店版年订阅或永久使用权。首次试用、购买和续订请用商店版。

[官网](https://dirdeck.com/) · [性能实测](https://dirdeck.com/benchmarks/) · [Mac 版 Everything 搜索](https://dirdeck.com/everything-for-mac/) · [压缩包免解压编辑](https://dirdeck.com/archive-manager-mac/) · [对比 Apple 访达](https://dirdeck.com/compare/dirdeck-vs-finder/) · [使用说明](https://dirdeck.com/guide/) · [更新日志](https://dirdeck.com/changelog/) · [联系方式](https://dirdeck.com/support/) · [隐私政策](https://dirdeck.com/privacy/) · [使用条款](https://dirdeck.com/terms/)

<a id="wechat"></a>

## DirDeck 微信用户交流群

用微信扫码进群，聊聊你平时怎么整理文件，也可以直接问用法。

<a href="https://dirdeck.com/support/#wechat"><img src="https://dirdeck.com/wechat-group.png" width="236" height="236" alt="DirDeck 微信用户交流群二维码"></a>

群码定期失效。扫码失败时，请[查看官网群码](https://dirdeck.com/support/#wechat)或[发邮件索取邀请](mailto:fxapps@163.com)。

## 一起把日常文件工作变顺手

这里是 DirDeck 的官方产品社区与反馈仓库，**不包含应用源代码**。欢迎用中文或英文交流使用问题与功能建议。

- **遇到问题：** [提交问题反馈](https://github.com/fuxiaoai/dirdeck-community/issues/new?template=bug_report.yml)，附上应用与 macOS 版本、复现步骤、预期和实际结果。
- **有个想法：** [提出功能建议](https://github.com/fuxiaoai/dirdeck-community/issues/new?template=feature_request.yml)，说说要完成什么，以及哪里不顺手。
- **想跟进进展：** [浏览已有 Issues](https://github.com/fuxiaoai/dirdeck-community/issues)，也可以补充相同场景。

Issues 公开可见，上传前请隐藏私人文件名、路径与账号信息。购买、订单或需要私下沟通的事项，请联系 [fxapps@163.com](mailto:fxapps@163.com)。[阅读反馈指南 →](CONTRIBUTING.md)
