/**
 * Holo brand — host half.
 *
 * Two jobs:
 *  1. The browser half (./client.js) restyles the sidebar brand mark/wordmark;
 *     this host entry exists so the bundle can be composed into the profile and
 *     so the plugin page gets its own icon-restamp controls.
 *  2. Desktop icon restamp routes (Windows):
 *       GET  /brand-holo/icon/status   → { ok, version, exePatched, trayOk, pngOk, ... }
 *       POST /brand-holo/icon/reapply  → runs scripts/reapply-icon.ps1 and returns its log
 *     DSH updates overwrite DeepSeek Harness.exe / resources\icon.png / tray.ico,
 *     which makes the app icon fall back to the default whale. The button on the
 *     plugin page calls reapply to stamp the Holo icon back on (rcedit + backups +
 *     shortcuts). Both routes require an authenticated caller.
 */
import { execFile } from 'node:child_process'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

export const name = 'brandHolo'
export const inject = ['webServer']

const DIR = dirname(fileURLToPath(import.meta.url))
const SCRIPT = join(DIR, 'scripts', 'reapply-icon.ps1')

function runScript(extraArgs, timeoutMs) {
  return new Promise((resolve) => {
    execFile('powershell.exe', ['-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass', '-File', SCRIPT, ...extraArgs], {
      windowsHide: true,
      timeout: timeoutMs,
      maxBuffer: 4 * 1024 * 1024,
    }, (error, stdout, stderr) => {
      resolve({
        code: error && typeof error.code === 'number' ? error.code : (error ? 1 : 0),
        error,
        stdout: String(stdout || ''),
        stderr: String(stderr || ''),
      })
    })
  })
}

function jsonOf(text) {
  const start = text.indexOf('{')
  const end = text.lastIndexOf('}')
  if (start < 0 || end <= start) return null
  try { return JSON.parse(text.slice(start, end + 1)) } catch (error) { return null }
}

function send(res, status, obj) {
  res.statusCode = status
  res.setHeader('Content-Type', 'application/json; charset=utf-8')
  res.setHeader('Cache-Control', 'no-store')
  res.end(JSON.stringify(obj))
}

/** Register a route, tolerating a duplicate from another composed row of this same package. */
function registerSafe(webServer, options) {
  try {
    return webServer.register(options)
  } catch (error) {
    if (error && /duplicate/i.test(String(error.message || error))) return () => {}
    throw error
  }
}

export function apply(ctx) {
  const webServer = ctx.webServer
  if (!webServer || typeof webServer.register !== 'function') return () => {}

  const statusRoute = registerSafe(webServer, {
    kind: 'exact',
    path: '/brand-holo/icon/status',
    auth: 'required',
    handler: async (req, res) => {
      if (req.method !== 'GET' && req.method !== 'HEAD') { send(res, 405, { ok: false, error: '只接受 GET' }); return }
      if (process.platform !== 'win32') { send(res, 200, { ok: false, error: '图标重打仅支持 Windows', unsupported: true }); return }
      const r = await runScript(['-Status'], 60000)
      const info = jsonOf(r.stdout)
      if (info === null) send(res, 500, { ok: false, error: (r.stderr || r.stdout || r.error && r.error.message || '状态查询失败').trim().slice(0, 500) })
      else send(res, 200, info)
    },
  })

  const reapplyRoute = registerSafe(webServer, {
    kind: 'exact',
    path: '/brand-holo/icon/reapply',
    auth: 'required',
    handler: async (req, res) => {
      if (req.method !== 'POST') { send(res, 405, { ok: false, error: '只接受 POST' }); return }
      if (process.platform !== 'win32') { send(res, 200, { ok: false, error: '图标重打仅支持 Windows', unsupported: true }); return }
      const r = await runScript([], 120000)
      const log = ((r.stdout || '') + '\n' + (r.stderr || '')).trim().split(/\r?\n/).filter((line) => line.trim() !== '').slice(-30)
      if (r.code !== 0 && r.code !== null && r.code !== undefined) {
        send(res, 500, { ok: false, error: (r.error && r.error.message) || '重打失败', log })
        return
      }
      const st = await runScript(['-Status'], 60000)
      send(res, 200, { ok: true, log, status: jsonOf(st.stdout) })
    },
  })

  ctx.effect(() => () => { statusRoute(); reapplyRoute() }, 'brand-holo: icon restamp routes')
}
