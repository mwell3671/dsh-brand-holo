"""Regenerate client.js from assets/brand-avatar.b64 (UTF-8 safe, no PowerShell round-trip).

Usage:  python build-client.py
Reads the package name from package.json so the same generator works for the
local `@local/brand-holo` package and the public `dsh-brand-holo` package.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "package.json"), encoding="utf-8") as fh:
    PACKAGE = json.load(fh)["name"]
with open(os.path.join(BASE, "assets", "brand-avatar.b64"), encoding="utf-8") as fh:
    b64 = fh.read().strip()

TITLE = "赫萝"
CN = "狼与香辛料"
EN = "Spice and Wolf"

CSS = r"""
/* Holo brand lockup — replaces the sidebar's official mark and wordmark.
   Scoped to the sidebar brand classes, so a host rename degrades to a no-op. */
[class*="brandIdentity"] {
  gap: 7px !important;
  align-items: center !important;
  height: 34px !important;
}

[class*="brandMark"] {
  width: 27px !important;
  height: 27px !important;
  flex: 0 0 27px !important;
  border-radius: 50% !important;
  background-image: url("data:image/png;base64,__AVATAR__") !important;
  background-size: cover !important;
  background-position: 50% 42% !important;
  background-repeat: no-repeat !important;
  box-shadow:
    0 0 0 1.5px rgba(170, 122, 62, 0.55),
    0 0 0 3px rgba(255, 250, 240, 0.65),
    0 1px 4px rgba(80, 52, 20, 0.22) !important;
  overflow: hidden !important;
}

[class*="brandMark"] > * {
  display: none !important;
}

[class*="brandName"] {
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  align-items: flex-start !important;
  height: 34px !important;
  gap: 0 !important;
  font-size: 0 !important;
  line-height: 1 !important;
  letter-spacing: 0 !important;
}

[class*="brandName"] > *:not(.holo-lockup) {
  display: none !important;
}

.holo-lockup {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: flex-start;
  gap: 0;
  font-size: 0;
  line-height: 1;
  pointer-events: none;
}

.holo-lockup .holo-title {
  display: block;
  font-family: "KaiTi", "STKaiti", "楷体", "Kaiti SC", "Songti SC", serif;
  font-size: 16px;
  font-weight: 700;
  line-height: 1.08;
  letter-spacing: 2.2px;
  text-indent: 1px;
  color: var(--dsw-alias-label-primary, #33291C);
  text-shadow: 0 1px 0 rgba(255, 252, 245, 0.55);
}

.holo-lockup .holo-cn {
  display: block;
  margin-top: 1px;
  font-family: "KaiTi", "STKaiti", "楷体", "Kaiti SC", "Songti SC", serif;
  font-size: 7.5px;
  font-weight: 400;
  line-height: 1.15;
  letter-spacing: 2.3px;
  text-indent: 1px;
  color: var(--dsw-alias-label-tertiary, #8C7A61);
}

.holo-lockup .holo-en {
  display: block;
  margin-top: 1px;
  font-family: "Montserrat", "Segoe UI", "Helvetica Neue", sans-serif;
  font-size: 6.8px;
  font-weight: 500;
  line-height: 1.2;
  letter-spacing: 1.35px;
  color: var(--dsw-alias-label-caption, #A5947C);
  opacity: 0.95;
}

/* ---- plugin page card ------------------------------------------------- */
.hb-card {
  position: relative;
  margin: 2px 0 10px;
  padding: 22px 20px 18px;
  border-radius: 16px;
  border: 0.5px solid var(--dsw-alias-border-l2, rgba(128, 96, 48, .22));
  background:
    radial-gradient(120% 90% at 50% 0%, rgba(224, 174, 92, .18), rgba(224, 174, 92, 0) 70%),
    var(--dsw-alias-bg-layer-2, rgba(255, 255, 255, .04));
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  gap: 8px;
  overflow: hidden;
}

.hb-avatar {
  width: 84px;
  height: 84px;
  border-radius: 50%;
  border: 2px solid rgba(224, 174, 92, .65);
  box-shadow: 0 0 0 4px rgba(224, 174, 92, .16), 0 6px 18px rgba(0, 0, 0, .18);
  object-fit: cover;
  background: #fff9ef;
  flex: none;
}

.hb-name {
  margin: 4px 0 0;
  font-family: "KaiTi", "STKaiti", "楷体", "Kaiti SC", "Songti SC", serif;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: 3px;
  text-indent: 3px;
  color: var(--dsw-alias-label-primary, #33291C);
}

.hb-sub {
  font-size: 12px;
  line-height: 1.4;
  letter-spacing: 1.4px;
  color: var(--dsw-alias-label-secondary, #8C7A61);
}

.hb-chip-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  justify-content: center;
  margin-top: 2px;
}

.hb-chip {
  font-size: 11px;
  line-height: 1.5;
  padding: 2px 10px;
  border-radius: 999px;
  border: 0.5px solid var(--dsw-alias-border-l2, rgba(0, 0, 0, .1));
  color: var(--dsw-alias-label-secondary, #8C7A61);
  background: var(--dsw-alias-bg-layer-1, transparent);
}

.hb-chip[data-ok="1"] {
  color: var(--dsw-alias-label-primary, #33291C);
  border-color: rgba(224, 174, 92, .55);
  background: rgba(224, 174, 92, .13);
}

.hb-why {
  margin: 4px 0 0;
  max-width: 560px;
  font-size: 12px;
  line-height: 1.7;
  text-align: left;
  color: var(--dsw-alias-label-secondary, #8C7A61);
}

.hb-btn {
  margin-top: 6px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 9px 22px;
  border-radius: 999px;
  border: 1px solid rgba(160, 110, 50, .55);
  font-size: 14px;
  font-weight: 600;
  letter-spacing: .06em;
  cursor: pointer;
  color: #fff8ea;
  background: linear-gradient(135deg, #b8863f, #8a5a22);
  box-shadow: 0 4px 14px rgba(120, 80, 30, .28), inset 0 1px 0 rgba(255, 255, 255, .18);
  transition: transform .12s ease, box-shadow .2s ease, filter .2s ease;
}

.hb-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  filter: brightness(1.06);
  box-shadow: 0 6px 18px rgba(120, 80, 30, .35), inset 0 1px 0 rgba(255, 255, 255, .18);
}

.hb-btn:active:not(:disabled) { transform: translateY(0); }
.hb-btn:disabled { opacity: .62; cursor: default; }

.hb-note {
  margin: 2px 0 0;
  max-width: 560px;
  font-size: 12px;
  line-height: 1.55;
  text-align: left;
  white-space: pre-wrap;
  color: var(--dsw-alias-label-secondary, #8C7A61);
}

.hb-note[data-error="1"] { color: var(--dsw-alias-label-error, #B4432F); }

.hb-log {
  margin: 0;
  max-width: 560px;
  max-height: 120px;
  overflow: auto;
  padding: 8px 10px;
  border-radius: 8px;
  background: var(--dsw-alias-bg-layer-1, rgba(0, 0, 0, .04));
  color: var(--dsw-alias-label-secondary, #8C7A61);
  font: 11px/1.5 Consolas, monospace;
  text-align: left;
  white-space: pre-wrap;
}
""".replace("__AVATAR__", b64)

js = """// Holo brand — browser half.
//
// 1. Replaces the sidebar mark/wordmark with a Holo portrait + a
//    赫萝 / 狼与香辛料 / Spice and Wolf lockup (CSS + MutationObserver).
// 2. Contributes the bundle/row config card on this plugin's own page in the
//    plugin manager: a hero with the Holo avatar, a status line and a button
//    that re-stamps the desktop icon after a DSH update.
window.__ModuleLoader__.load({
  id: __PACKAGE__,
  factory(require) {
    const PACKAGE = __PACKAGE__
    const AVATAR = 'data:image/png;base64,__AVATAR_B64__'
    const CSS = __CSS__
    const TITLE = __TITLE__
    const CN = __CN__
    const EN = __EN__
    const TAG = PACKAGE + '/brand.css'

    let React = null
    try { React = require('react') } catch (error) { React = null }

    const mountStyle = () => {
      if (document.querySelector('style[data-plugin-css="' + TAG + '"]') !== null) return
      const tag = document.createElement('style')
      tag.dataset.plugin = PACKAGE
      tag.dataset.pluginCss = TAG
      tag.textContent = CSS
      document.head.appendChild(tag)
    }

    const makeLockup = () => {
      const box = document.createElement('span')
      box.className = 'holo-lockup'
      box.setAttribute('aria-hidden', 'true')
      for (const [cls, text] of [['holo-title', TITLE], ['holo-cn', CN], ['holo-en', EN]]) {
        const line = document.createElement('span')
        line.className = cls
        line.textContent = text
        box.appendChild(line)
      }
      return box
    }

    const park = (nameBox) => {
      if (nameBox === null || nameBox === undefined) return
      if (nameBox.querySelector('.holo-lockup') !== null) return
      nameBox.appendChild(makeLockup())
    }

    let cached = null
    const ensure = () => {
      if (cached !== null && cached.isConnected && cached.querySelector('.holo-lockup') !== null) return
      const boxes = document.querySelectorAll('[class*="brandName"]')
      for (const box of boxes) {
        park(box)
        cached = box
      }
    }

    let scheduled = false
    const schedule = () => {
      if (scheduled) return
      scheduled = true
      const run = () => {
        scheduled = false
        try { ensure() } catch (error) { /* the host is mid-render; next mutation retries */ }
      }
      if (typeof requestAnimationFrame === 'function') requestAnimationFrame(run)
      else setTimeout(run, 16)
    }

    const mount = () => {
      if (typeof document === 'undefined' || document.head === null) return () => {}
      mountStyle()
      ensure()
      let observer = null
      if (typeof MutationObserver === 'function' && document.body !== null) {
        observer = new MutationObserver(schedule)
        observer.observe(document.body, { childList: true, subtree: true })
      }
      return () => {
        if (observer !== null) observer.disconnect()
        try {
          for (const el of document.querySelectorAll('.holo-lockup')) el.remove()
          for (const el of document.querySelectorAll('style[data-plugin-css="' + TAG + '"]')) el.remove()
        } catch (error) { /* ignore */ }
      }
    }

    const makeCard = () => {
      const h = React.createElement
      return function HoloBrandPageCard() {
        const [status, setStatus] = React.useState(null)
        const [busy, setBusy] = React.useState(false)
        const [note, setNote] = React.useState('')
        const [log, setLog] = React.useState([])
        const [failed, setFailed] = React.useState(false)

        const loadStatus = React.useCallback(() => {
          fetch('/brand-holo/icon/status', { cache: 'no-store' })
            .then((res) => res.ok ? res.json() : null)
            .then((data) => { if (data !== null) setStatus(data) })
            .catch(() => { /* host route unavailable */ })
        }, [])

        React.useEffect(() => { loadStatus() }, [loadStatus])

        const apply = async () => {
          if (busy) return
          setBusy(true)
          setNote('正在把赫萝贴回去…')
          setLog([])
          setFailed(false)
          try {
            const res = await fetch('/brand-holo/icon/reapply', { method: 'POST' })
            let data = null
            try { data = await res.json() } catch (error) { data = null }
            if (res.ok && data !== null && data.ok) {
              setNote('赫萝图标已重新贴好。完全退出并重新打开 DSH 后生效。')
              if (Array.isArray(data.log)) setLog(data.log)
              if (data.status) setStatus(data.status)
            } else {
              setFailed(true)
              setNote('重打失败：' + ((data && data.error) || ('HTTP ' + res.status)))
              if (data && Array.isArray(data.log)) setLog(data.log)
            }
          } catch (error) {
            setFailed(true)
            setNote('重打失败：' + String(error && error.message ? error.message : error))
          } finally {
            setBusy(false)
          }
        }

        const chips = []
        let unsupported = false
        if (status !== null) {
          if (status.unsupported || status.ok === false) {
            unsupported = true
            chips.push(h('span', { key: 's0', className: 'hb-chip' }, status.error || '仅支持 Windows'))
          } else {
            if (status.version) chips.push(h('span', { key: 'v', className: 'hb-chip' }, 'DSH ' + status.version))
            if (status.exePatched === true && status.trayOk && status.pngOk) {
              chips.push(h('span', { key: 'st', className: 'hb-chip', 'data-ok': '1' }, '图标：已是赫萝'))
            } else if (status.exePatched === false || status.trayOk === false || status.pngOk === false) {
              chips.push(h('span', { key: 'st', className: 'hb-chip' }, '图标：被更新顶回了小鲸鱼'))
            } else {
              chips.push(h('span', { key: 'st', className: 'hb-chip' }, '图标状态未知'))
            }
          }
        }

        return h('div', { className: 'hb-card' },
          h('img', { className: 'hb-avatar', src: AVATAR, alt: '', draggable: false }),
          h('div', { className: 'hb-name' }, TITLE),
          h('div', { className: 'hb-sub' }, CN + ' · ' + EN),
          chips.length > 0 ? h('div', { className: 'hb-chip-row' }, chips) : null,
          h('p', { className: 'hb-why' },
            '为什么这里有个按钮？DSH 每次升级都会用新版安装包覆盖程序、托盘与窗口图标——桌面和任务栏里的赫萝就变回了默认的小鲸鱼。'
            + '点下面的按钮，把程序图标、托盘图标与快捷方式一起重新贴回来；原版文件会自动备份为 .orig，重开 DSH 后生效。'),
          h('button', { type: 'button', className: 'hb-btn', disabled: busy || unsupported, onClick: apply },
            busy ? '正在贴回去…' : '把赫萝图标贴回 DSH'),
          note !== '' ? h('p', { className: 'hb-note', 'data-error': failed ? '1' : undefined }, note) : null,
          log.length > 0 ? h('pre', { className: 'hb-log' }, log.join('\\n')) : null)
      }
    }

    return {
      name: 'brandHolo',
      apply(ctx) {
        if (ctx !== undefined && ctx !== null && typeof ctx.effect === 'function') {
          ctx.effect(() => mount(), 'brand-holo: sidebar lockup')
        } else {
          mount()
        }
        if (React !== null && ctx !== undefined && ctx !== null && typeof ctx.inject === 'function') {
          ctx.inject(['slots'], (sctx) => {
            const Card = makeCard()
            sctx.slots.inject('plugins.bundle.config', () => sctx.slots.register({
              name: 'plugins.bundle.config',
              key: PACKAGE,
            }, (props) => {
              if (props && props.view === 'summary') return '赫萝图标与侧栏品牌'
              return React.createElement(Card, null)
            }))
            sctx.slots.inject('plugins.row.config', () => sctx.slots.register({
              name: 'plugins.row.config',
              key: PACKAGE + '#brand-holo',
            }, (props) => {
              if (props && props.view === 'summary') return '赫萝图标与侧栏品牌'
              return React.createElement(Card, null)
            }))
          })
        }
      },
    }
  },
})
""".replace("__CSS__", json.dumps(CSS)).replace("__TITLE__", json.dumps(TITLE)).replace("__CN__", json.dumps(CN)).replace("__EN__", json.dumps(EN)).replace("__PACKAGE__", json.dumps(PACKAGE)).replace("__AVATAR_B64__", b64)

path = os.path.join(BASE, "client.js")
with open(path, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(js)
print("wrote", path, os.path.getsize(path), "package", PACKAGE)
