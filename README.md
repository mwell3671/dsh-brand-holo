# dsh-brand-holo

为 **DeepSeek Harness (DSH)** 打造的《狼与香辛料》赫萝侧栏品牌插件：把左侧栏顶部的官方图标与 wordmark 换成赫萝头像圆标 + 三行排版。

![预览](assets/brand-preview.png)

## 效果

| | 替换前 | 替换后 |
|---|---|---|
| 图标 | 官方标 | 赫萝头像（透明底 Q 版抠图，暖金描边 + 米白外环，深浅主题自动适配） |
| 文字 | 官方 wordmark | `赫萝`（楷体粗体 16px）<br>`狼与香辛料`（楷体 7.5px）<br>`Spice and Wolf`（Montserrat 6.8px） |

实现方式：客户端插件注入一段 CSS 覆盖侧栏品牌区的 `brandMark` / `brandName` 节点，并用 `MutationObserver` 在宿主重渲染时重新挂上自己的 lockup。不改宿主模板、不替换 slot、不依赖主题插件，单独安装即可用；卸载即恢复官方品牌。

## 安装

在 DSH 的「插件」页里点击「添加插件」，填入本仓库地址（`github:mwell3671/dsh-brand-holo` 或仓库链接）安装并启用。

手动方式：把本目录放进 `~/.dsh/plugins/dsh-brand-holo`，在 profile（如 `~/.dsh/profiles/desktop`）的 `package.json` 中：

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

## 兼容性

- 测试环境：DSH `0.3.0-rc.2`（Desktop，Windows）。
- `engines.dsh: ">=0.3.0-rc.2 <0.4.0-0"`。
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

## License

MIT，见 [LICENSE](LICENSE)。基于 [1015677515/dsh-theme-holo](https://github.com/1015677515/dsh-theme-holo) 的侧栏品牌改造并独立成包。
