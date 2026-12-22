# <img src="assets/icon.png" width="40" height="40" align="absmiddle" alt="DirDeck icon"> Mac file management. Redefined. <sup><sub>[简体中文](README.md) · English</sub></sup>

DirDeck is a file manager for Mac. Open project and delivery folders side by side, press Space to read documents inside an archive, or put a stack of PDFs in order before merging them. Find files, edit them and free up disk space in one app.

<p>
  <a href="https://apps.apple.com/cn/app/dirdeck/id6794571378?mt=12"><strong>View on the Mac App Store</strong></a> ·
  <a href="https://dirdeck.com/en/">Explore the website</a> ·
  <a href="https://dirdeck.com/en/benchmarks/">Benchmarks</a> ·
  <a href="https://dirdeck.com/en/guide/">User Guide</a> ·
  <a href="https://github.com/fuxiaoai/dirdeck-community/issues/new/choose">Feedback & ideas</a> ·
  <a href="#wechat">WeChat group</a>
</p>
<p><sub>macOS 15 or later · 7-day full-feature trial · No DirDeck account required</sub></p>

![DirDeck workspace with project, source and delivery folders side by side, plus tabs and favorites](assets/screenshots/workspaces.webp)

## What's new in DirDeck 2.4? (Live on Mac App Store & Website Edition)

- **Multi-fold faster Lightning Search with zero blocking.** 1M-file exact lookup takes 3.2 ms (~18× faster than native macOS Spotlight at 59.4 ms), and queries during live index sync finish in 1.5 ms with no spinner.
- **Brand-new Feed and Waterfall views.** Scroll 5,000 photos at 0.62 ms with zero stalls and ~33% less RAM than traditional Icon view.
- **Cross-folder File Mind Map links & zoom shortcuts.** Connect files across directories with short notes, and zoom thumbnails smoothly with `⌘=` / `⌘-` / `⌘0` or scroll wheel.
- **ZIP64 large-folder packing & single-file extraction.** Zipping 256 MB of video takes 0.13 s (~30× faster than macOS `ditto` at 3.84 s), and tail-entry ZIP64 preview opens in 15.3 ms without unpacking.
- **2–3× faster switching than Apple Finder.** Tab switching runs in 42.8 ms (vs. Finder 127.1 ms) and Back/Forward in 143.6 ms (vs. Finder 290.2 ms), with ~129 MiB steady RAM.

[Read the full 2.4 release notes (26 upgrades) →](https://dirdeck.com/en/changelog/#v2-4) · [See verified speed benchmarks →](https://dirdeck.com/en/benchmarks/) · [DirDeck vs. Apple Finder →](https://dirdeck.com/en/compare/dirdeck-vs-finder/)

## From finding a file to freeing up space

[Browse & organize](#browse) · [Super Preview](#preview) · [Archives](#archives) · [Lightning Search](#search) · [File tools](#tools) · [Disk cleanup](#storage) · [Desktop](#desktop) · [Within reach](#floating)

<sub>Real product screenshots below show the Chinese interface. Features depend on your installed version; see the App Store and changelog for public release information.</sub>

<a id="browse"></a>

## More folders. Less juggling.

Keep references, work in progress and delivery folders in separate tabs. Group tabs by project and give each group a color. Drag frequently used files and folders into favorites, then organize them into nested groups by client or task.

**Need to compare? Put them side by side.** Choose from 12 layouts with 1–4 panes. Each pane keeps its own browsing position, and files can be dragged between them. Save folders, tabs and layouts as a workspace to pick up later. Let it remember changes automatically, or update it only when you save.

![Nested favorites, tabs and folders open side by side](assets/screenshots/nested-bookmarks.webp)

**Forgot which subfolder a file is in?** View files from all subfolders in one list and filter them together. To see how the project fits together, expand branches in File Mind Map and press Space to preview a file. Moving or renaming a file on the map changes it on disk, too.

![Project folders and files expanded into branches in File Mind Map](assets/screenshots/file-mind-map.webp)

<a id="preview"></a>

## See what's inside. Then act on it.

Select a file and press **Space**. Preview 100+ formats, including images, PDFs, Office files, Markdown, audio and video. Explore folders and nested archives layer by layer. Once you've found the file, copy, rename, send or drag it out from the preview.

![Super Preview showing a folder, a Markdown document and the menu for sending a file](assets/screenshots/side-folder.webp)

<sub>Preview capabilities vary by format. Some formats depend on macOS and installed preview extensions.</sub>

<a id="archives"></a>

## Work inside archives like folders

Received a whole archive but only need one photo? Browse inside and drag it out, without extracting everything. Drag ordinary files into writable archives, too. Rename files, organize folders or edit supported text files, then write the changes back to the archive.

![Browsing an archive's folders and files with editing and file actions available inside](assets/screenshots/archive-browser.webp)

Create ZIP, 7Z or TAR archives, and read or extract RAR. Export just the selected items as a new archive. **Writing, encryption and split volumes depend on the format and file state.** Read-only formats can still be browsed and extracted.

<a id="search"></a>

## A little clue is enough to start

Lightning Search finds files by name, path and filters, with support for common Everything search syntax. Preview, copy, move or open a result directly, without navigating back to its folder.

![A query, filters and results in the Lightning Search window](assets/screenshots/dd-search.webp)

Authorize the locations you want to search and build the index first. Add an external drive from its device menu and keep it connected while searching. Content search returns results progressively; access permissions determine the search scope. [Read about search and permissions →](https://dirdeck.com/en/support/#faq)

<a id="tools"></a>

## Small jobs, done with a right-click

Need to submit a PDF but only have photos? Select them and create one from the menu. Oversized attachments, the wrong pages or inconsistent filenames can all be handled beside the files.

![Image context menu with crop, watermark, background removal, conversion and PDF creation tools](assets/screenshots/image-tools.webp)

| Your task | Do it in DirDeck |
| --- | --- |
| Prepare a batch of images | Crop, rotate, stitch, pixelate, watermark, remove backgrounds, resize, compress and convert |
| Deliver a few PDF pages | Merge, split, extract, rotate, compress or export as images |
| Make filenames consistent | Combine replacement, prefix, suffix and numbering rules; preview before applying |
| Change a file's format | Convert images, documents, PDFs, audio and video; available formats depend on the file and macOS support |
| Start from familiar content | Create documents, spreadsheets or code files from templates, or paste clipboard text and images as files |

| Extract PDF pages | Batch rename |
| --- | --- |
| ![Choosing the pages to extract from a PDF](assets/screenshots/pdf-tools.webp) | ![Combining batch rename rules and comparing original and proposed filenames](assets/screenshots/batch-rename.webp) |

<a id="storage"></a>

## Find out what’s filling up your Mac

Click a large block in the disk map to explore the folders inside it. Switch to Space Management to filter files by size, type or date. You can also check how much space WeChat, Lark and supported AI tools use on your Mac.

![Large files and categories for messaging and AI apps in Space Management](assets/screenshots/space-management.webp)

Expand a category to review individual caches and logs before choosing what to clear. When removing an app, review its related files and check for warnings about shared files.

| Disk Cleaner | App Uninstaller |
| --- | --- |
| ![Reviewing caches and logs by category](assets/screenshots/disk-cleaner.webp) | ![Checking the files associated with the selected app](assets/screenshots/app-uninstaller.webp) |

<a id="desktop"></a>

## A desktop with room to work

Group screenshots, documents and images automatically, or create dedicated areas for your projects. After granting access and enabling desktop management, search, preview and drag files right on the desktop. Grouping itself leaves files in place; move selected files into a new folder when you want to.

![Desktop organization with grouped files and file tools available from the desktop](assets/screenshots/desktop-organizer.webp)

<a id="floating"></a>

## The files you need, within reach

While DirDeck is running, move the pointer to your configured screen edge to reveal the **Floating Files**. Pin downloads, assets and projects as tabs. Search, press Space to preview, then drag a file into the app you're working in.

![Floating Files with pinned folders, file preview and actions beside the current task](assets/screenshots/floating-window.webp)

Collect files across windows in **File Transit**, then drag a group out when you reach its destination. The **Floating Orb** brings actions such as back, forward, compression and gathering files near your pointer. Choose and order the actions to suit your habits.

### Keep your familiar Mac habits

Import Finder favorites and keep using existing tags. Filter Recent items to show only files or folders. Customize context menus, folder icons, terminals and editors. Connect to SMB, AFP, NFS, WebDAV and read-only FTP through macOS-supported methods; writing depends on the protocol and server permissions.

## Start with your next file

**[View on the Mac App Store →](https://apps.apple.com/cn/app/dirdeck/id6794571378?mt=12)**

Requires macOS 15 or later. Try all features free for 7 days; the trial itself does not charge you automatically. Afterward, choose annual or lifetime access. Annual access renews automatically; prices and purchase terms are shown in the App Store and purchase screen.

Want folders to open in DirDeck by default? On a supported Mac running macOS 26 or later, the [Website Edition preview](https://dirdeck.com/en/direct/) can use your active annual subscription or lifetime access from the App Store Edition on the same Mac. Use the App Store Edition for trials, purchases and renewals.

[Website](https://dirdeck.com/en/) · [Speed Benchmarks](https://dirdeck.com/en/benchmarks/) · [Everything Alternative for Mac](https://dirdeck.com/en/everything-for-mac/) · [Mac Archive Manager](https://dirdeck.com/en/archive-manager-mac/) · [DirDeck vs. Apple Finder](https://dirdeck.com/en/compare/dirdeck-vs-finder/) · [User Guide](https://dirdeck.com/en/guide/) · [Changelog](https://dirdeck.com/en/changelog/) · [Contact](https://dirdeck.com/en/support/) · [Privacy](https://dirdeck.com/en/privacy/) · [Terms](https://dirdeck.com/en/terms/)

<a id="wechat"></a>

## DirDeck WeChat group

Scan with WeChat to ask questions and share how you organize your files.

<a href="https://dirdeck.com/en/support/#wechat"><img src="https://dirdeck.com/wechat-group.png" width="236" height="236" alt="QR code for the DirDeck WeChat group"></a>

Group invitations expire. If the code no longer works, [check the website](https://dirdeck.com/en/support/#wechat) or [email us for an invitation](mailto:fxapps@163.com).

## Help make everyday file work better

This is DirDeck's official product community and feedback repository. **It does not contain the application's source code.** Feedback in English or Chinese is welcome.

- **Something went wrong:** [Report a bug](https://github.com/fuxiaoai/dirdeck-community/issues/new?template=bug_report.yml). Include your app and macOS versions, steps to reproduce, and expected and actual results.
- **Have an idea:** [Suggest a feature](https://github.com/fuxiaoai/dirdeck-community/issues/new?template=feature_request.yml). Tell us what you want to accomplish and what gets in the way.
- **Follow progress:** [Browse existing issues](https://github.com/fuxiaoai/dirdeck-community/issues) and add details about similar experiences.

Issues are public. Hide private filenames, paths and account information before uploading anything. For purchases, orders or matters that need a private conversation, email [fxapps@163.com](mailto:fxapps@163.com). [Read the contribution guide →](CONTRIBUTING.md#english)
