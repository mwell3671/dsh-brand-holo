# Changelog

## 1.2.3 — 2026-12-28

- Added DSH `0.4.0-rc.1` compatibility declaration; `engines.dsh` and `dsh.compatibility.dsh` now cover both the 0.3 line and `>=0.4.0-rc.1 <0.5.0-0`.
- Verified on DSH Desktop `0.4.0-rc.1` (Windows): the Holo sidebar lockup renders after a full restart.
- Refreshed the README compatibility section for the 0.4 release.

## 1.2.2 — 2026-12-18

- `package.json` 的 `description` 改为清晰的中文简介（插件市场与插件页直接显示），不再显示英文。
- README 新增「截图」章节：侧栏品牌区、开始菜单图标、任务栏图标；手动安装的措辞改顺。

## 1.2.1 — 2026-12-18

- DSH `0.3.0-rc.3` compatibility metadata added (`dsh.compatibility.dshReleases` and `engines.dsh`).
- Verified the authenticated icon status/reapply routes use the explicit `auth: "required"` policy and that the generated client matches its source assets.
- Package metadata now points at the maintained `mwell3671/dsh-brand-holo` releases.

## 1.2.0 — 2026-12-17

- Plugin page card, one-click Holo icon reapply, localized title/icon, bundled rcedit and Windows running-process re-stamp fixes.

## 1.1.0 — 2026-12-16

- Holo app/desktop/tray icon assets, `reapply-icon.ps1`, and the README icon section.

## 1.0.0 — 2026-12-16

- Initial Holo sidebar brand plugin: portrait and the 赫萝 / 狼与香辛料 / Spice and Wolf lockup.
