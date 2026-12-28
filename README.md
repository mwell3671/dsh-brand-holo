# dsh-brand-holo

为 **DeepSeek Harness (DSH)** 打造的《狼与香辛料》赫萝侧栏插件：把左侧栏顶部的官方图标与 wordmark 换成赫萝头像圆标 + 三行排版。

![预览](assets/brand-preview.png)
![图标效果](icons/preview-result.png)

## 效果

| | 替换前 | 替换后 |
|---|---|---|
| 图标 | 官方标 | 赫萝头像（透明底 Q 版抠图，暖金描边 + 米白外环，深浅主题自动适配） |
| 文字 | 官方 wordmark | `赫萝`（楷体粗体 16px）<br>`狼与香辛料`（楷体 7.5px）<br>`Spice and Wolf`（Montserrat 6.8px） |

实现方式：客户端插件注入一段 CSS 覆盖侧栏品牌区的 `brandMark` / `brandName` 节点，并用 `MutationObserver` 在宿主重渲染时重新挂上自己的 lockup。不改宿主模板、不替换 slot、不依赖主题插件，单独安装即可用；卸载即恢复官方品牌。

## 安装

在 DSH 的「插件」页里点击「添加插件」，填入本仓库地址（`github:mwell3671/dsh-brand-holo` 或仓库链接）安装并启用。

手动安装：把本目录复制到 `~/.dsh/plugins/dsh-brand-holo`（Windows 下即 `C:\Users\<你>\.dsh\plugins\dsh-brand-holo`），再编辑 profile（如 `~/.dsh/profiles/desktop`）里的 `package.json`：

```jsonc
{
  "dependencies": {
    "dsh-brand-holo": "link:C:/Users/<你>/.dsh/plugins/dsh-brand-holo"
  },
  "dsh": {
    "profile": {
      "bundles": [ /* ... */, "dsh-brand-holo" ]
    }
  }
}
```

然后重启 DSH。

> 仅建议与 `dsh-theme-holo`（赫萝主题）搭配使用；单独安装同样生效。

## 截图

DSH 左侧栏顶部的赫萝品牌区（头像 +「赫萝 / 狼与香辛料 / Spice and Wolf」）：

![侧栏品牌区](docs/screenshots/sidebar-brand.png)

开始菜单里的赫萝图标：

![开始菜单图标](docs/screenshots/start-menu.png)

固定在任务栏上的赫萝图标：

![任务栏图标](docs/screenshots/taskbar.png)

## 插件页卡片与一键把赫萝图标贴回 DSH

装好后，在「插件」列表里这一条会显示赫萝头像（`package.json` 的 `icon` 字段 +
`locale/*.json` 的本地化标题/描述），点进去详情页顶部会有一张专属的「赫萝」卡片：

- 上面是 84px 的赫萝头像圆标 + 标题「赫萝」+「狼与香辛料 · Spice and Wolf」；
- 一行状态 chip：当前 DSH 版本、图标是否已是赫萝（程序 / 托盘 / 窗口 PNG 三项）；
- 一个按钮 **「把赫萝图标贴回 DSH」**，点了直接在宿主里跑重打流程（写 exe 内嵌图标、
  替换 `tray.ico` 与 `icon.png`、改开始菜单/桌面/任务栏快捷方式），几秒后返回日志；
- 一段说明回答「**为什么这里有个按钮**」：DSH 每次升级都会用新版安装包覆盖程序、托盘与
  窗口图标，桌面和任务栏里的赫萝会变回默认小鲸鱼；这个按钮就是把赫萝贴回去，不必再开终端。

实现上：

- 浏览器半通过 `plugins.bundle.config`（key 为包名）/ `plugins.row.config`（key 为
  `<包名>#brand-holo`）两个插槽注册这张卡片；
- 宿主半注册两条需要登录的路由：`GET /brand-holo/icon/status` 返回状态 JSON，
  `POST /brand-holo/icon/reapply` 执行 `scripts/reapply-icon.ps1` 并回传日志；
- 仅 Windows 可用（其他平台显示不支持并禁用按钮）；点完按钮后**完全退出并重开 DSH** 才会在任务栏看到新图标。

## 应用 / 桌面 / 托盘图标（Windows）

仓库里的 `icons/` 是一套同源的赫萝 Windows 图标，`scripts/reapply-icon.ps1` 可一把替换
（插件页的按钮调用的就是它；仓库已随带 `scripts/rcedit-x64.exe`，不必另装）：

| 文件 | 用途 |
|---|---|
| `icons/holo-tileE.ico` | **软件图标**：内嵌进 `DeepSeek Harness.exe`，任务栏 / Alt-Tab / 窗口图标都走它；多尺寸 16/20/24/32/40/48/64/96/128/256 |
| `icons/holo-tileE.ico` | **桌面 / 开始菜单 / 任务栏固定快捷方式图标**：脚本把 `.lnk` 的 `IconLocation` 指向它 |
| `icons/holo-tray.ico` | **小图标**：系统托盘 `resources/tray.ico` |
| `icons/holo-tileE-512.png` | 窗口图标 PNG：`resources/icon.png`（512px；另有 `holo-256.png` 备用） |
| `icons/preview-result.png` | 效果预览 |

一键应用（PowerShell）：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\reapply-icon.ps1 -Install "E:\dsh"
# 如需指定 rcedit：
powershell -ExecutionPolicy Bypass -File scripts\reapply-icon.ps1 -Install "E:\dsh" -Rcedit "C:\path\rcedit-x64.exe"
```

脚本做的事：

1. 用 rcedit 把 `holo-tileE.ico` 写进 `DeepSeek Harness.exe`（先打副本、用 `ELECTRON_RUN_AS_NODE` 自检可执行再替换；原 exe 首次备份为 `DeepSeek Harness.exe.orig`）；
2. 替换 `resources\tray.ico` 与 `resources\icon.png`（首次备份 `.orig`）；
3. 改写开始菜单 / 桌面 / 任务栏固定项的 `.lnk` 的 `IconLocation` 指向 `holo-tileE.ico`；
4. 运行 `ie4uinit.exe -show` 刷新图标缓存。

**完成后请完全退出 DSH 再重新打开**——正在运行的进程图标要重启才会重画。

rcedit 不在 PATH 时会依次找 `scripts\rcedit-x64.exe`、`%TEMP%\rcedit-x64.exe`；都没有就 `npm pack rcedit`，解压取 `package\bin\rcedit-x64.exe` 放进来。

> **DSH 升级 / 重装会覆盖 exe、`tray.ico`、`icon.png`**（这就是「图标变回小鲸鱼」的原因），升级后重跑脚本即可。
> 不想跑脚本时：右键桌面快捷方式 → 属性 → 更改图标 → 选 `icons\holo-tileE.ico`（只影响快捷方式，不含 exe 内嵌图标与托盘）。
> 仅支持 Windows（exe 图标与 `.lnk`）；Web 版 / 其他系统只用侧栏品牌即可。

## 兼容性

- 测试环境：DSH `0.4.0-rc.1`（Desktop，Windows）；同时保留 `0.3.0-rc.2` / `0.3.0-rc.3` 的兼容声明。
- `engines.dsh: ">=0.3.0-rc.2 <0.4.0-0 || >=0.4.0-rc.1 <0.5.0-0"`。
- 选择器依赖侧栏品牌区的类名（`[class*="brandMark"]` / `[class*="brandName"]`，CSS-module 哈希后缀不敏感）；如未来 DSH 改名，插件会退化为「不产生视觉效果」而不会报错。

## 自定义

想换成别的角色名或头像：

1. 改 `build-client.py` 里的 `TITLE` / `CN` / `EN` 三行文字；
2. 把 `assets/brand-avatar.b64` 换成本地图片的 base64（`base64 -w0 avatar.png > assets/brand-avatar.b64`）；
3. 运行 `python build-client.py`，它会重新生成 `client.js`（内嵌头像与文字）。

## 文件

| 文件 | 说明 |
|---|---|
| `index.js` | Host 入口（无运行逻辑，仅让 bundle 可挂载） |
| `client.js` | 浏览器半：注入样式 + 挂载 lockup + MutationObserver（由 `build-client.py` 生成） |
| `cordis.patch.yml` | bundle patch：插入 `brand-holo` 行 |
| `build-client.py` | 由 `assets/brand-avatar.b64` 重建 `client.js` |
| `assets/brand-avatar.b64` / `brand-avatar.png` | 侧栏头像（base64 / PNG） |
| `assets/brand-preview.png` | 预览图 |
| `icons/holo-tileE.ico` / `holo-tray.ico` / `holo-tileE-512.png` / `holo-256.png` | 应用 / 托盘 / 快捷方式图标与窗口 PNG |
| `scripts/reapply-icon.ps1` | 一键重打 exe / 托盘 / icon.png / 快捷方式图标（Windows） |

## License

MIT，见 [LICENSE](LICENSE)。基于 [1015677515/dsh-theme-holo](https://github.com/1015677515/dsh-theme-holo) 的侧栏品牌改造并独立成包。
