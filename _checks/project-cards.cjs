// Render share cards from a complete local Jekyll build. No live site or external fonts.
const { chromium } = require('playwright')
const fs = require('node:fs')
const path = require('node:path')
const [build, ...ids] = process.argv.slice(2)
if (!build || !ids.length) throw Error('Usage: node _checks/project-cards.cjs <build> <id> [...]')
const root = path.resolve(build)
const origin = 'https://mvaneijgen.nl'

async function render() {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH })
  try {
    const page = await browser.newPage({ viewport: { width: 1200, height: 630 } })
    await page.route('**/*', route => {
      const url = new URL(route.request().url())
      const file = path.join(root, url.pathname, url.pathname.endsWith('/') ? 'index.html' : '')
      if (route.request().resourceType() === 'script' || url.origin !== origin || !fs.existsSync(file)) return route.abort()
      return route.fulfill({ path: file })
    })
    for (const id of ids) {
      if (!/^[a-z0-9-]+$/.test(id)) throw Error('Invalid project ID')
      await page.goto(origin + '/work/' + id + '/')
      const image = new URL(await page.locator('meta[property="og:image"]').getAttribute('content'))
      if (!new RegExp('^/img/work/' + id + '-case-[0-9]+[.]jpg$').test(image.pathname))
        throw Error('Use /img/work/' + id + '-case-<number>.jpg')
      await page.addStyleTag({ content: `
        .site-header, .case-back, .case .case-open, .site-footer, .case-related, .case-story { display: none }
        .container { padding: 0 }
        .case-header { height: 630px; padding: 58px; grid-template-columns: 430px 1fr; gap: 35px }
        .case-intro::before { content: 'mvaneijgen.nl / work'; font: 600 24px system-ui; color: #a7fff4 }
        .case-intro h1 { margin: 30px 0 20px; font-size: 64px }
        .case-intro p { margin: 0; font-size: 26px; }
      ` })
      await page.locator('.case-screen img').evaluate(img => img.decode())
      const card = page.locator('.case-header')
      const file = path.join(__dirname, '..', image.pathname)
      const bytes = await card.screenshot({path: file, type: 'jpeg', quality: 90})
      if (bytes.length >= 300000 || (await card.boundingBox()).height !== 630) throw Error('Check card for ' + id)
      console.log(image.pathname, bytes.length)
    }
  } finally { await browser.close() }
}
render().catch(error => { console.error(error); process.exitCode = 1 })
