// Shared profile for all projects. Edit the byline, bio and links below.
if (!customElements.get('maker-credit')) {
  const email = 'mitchel@at-alloy.nl'

  customElements.define('maker-credit', class extends HTMLElement {
    static get observedAttributes() { return ['avatar'] }

    constructor() {
      super()
      const root = this.attachShadow({ mode: 'open' })
      root.innerHTML = `
        <button type="button" class="byline" aria-haspopup="dialog">
          <picture><img width="22" height="22" alt=""></picture> Built by <strong>@mvaneijgen</strong>
        </button>
        <dialog aria-labelledby="maker-name" closedby="any">
          <article>
            <form method="dialog">
              <button class="close" aria-label="Close credits" autofocus>
                <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
                  <path d="M5 5l10 10M15 5L5 15" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
                </svg>
              </button>
            </form>
            <header>
              <picture><img width="68" height="68" alt=""></picture>
              <div>
                <h2 id="maker-name">Mitchel van Eijgen</h2>
                <span>Graphic designer who loves technology</span>
              </div>
            </header>
            <p>When something catches my eye, I usually want to try it. Or build it myself. I’ve lost track of where work ends and my hobbies begin.</p>
            <h3>Why I built <span id="project"></span></h3>
            <p id="reason"></p>
            <h3>We’re for hire</h3>
            <p>I work with Ruben and David at <a href="https://www.alloy.work/alloy/over-ons/" target="_blank" rel="noopener">Alloy</a>. We design and build websites and digital tools. Have a project in mind?</p>
            <footer>
              <a class="email" href="mailto:${email}">${email}</a>
              <a href="https://www.linkedin.com/in/mvaneijgen" target="_blank" rel="noopener">LinkedIn</a>
            </footer>
            <nav aria-label="More from Mitchel">
              <a href="https://mvaneijgen.nl/" target="_blank" rel="noopener">mvaneijgen.nl</a>
              <a href="https://github.com/mvaneijgen" target="_blank" rel="noopener">GitHub</a>
              <a href="https://codepen.io/mvaneijgen" target="_blank" rel="noopener">CodePen</a>
              <a href="https://www.reddit.com/u/mvaneijgen/" target="_blank" rel="noopener">Reddit</a>
              <a href="https://x.com/mvaneijgen" aria-label="X (Twitter)" target="_blank" rel="noopener">X</a>
            </nav>
          </article>
        </dialog>
        <style>
          :host { display: inline-flex; --accent-color: var(--credit-accent, #ecb66a); }
          * { box-sizing: border-box; }
          button { padding: 0; border: 0; background: none; color: inherit; font: inherit; cursor: pointer; }
          :focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }
          picture { flex: none; aspect-ratio: 1; overflow: hidden; border-radius: 50%; }
          picture img { display: block; width: 100%; height: auto; }
          :host([headshot]) img { transform: scale(2); transform-origin: 40% top; }
          .byline {
            display: inline-flex; align-items: center; gap: 4px; min-height: 36px;
            font: 400 13px/1.3 system-ui, sans-serif; white-space: nowrap;
          }
          .byline picture { width: 22px; margin-right: 4px; }
          .byline strong { color: var(--accent-color); font-weight: 600; }
          .byline:hover strong, a:hover { text-decoration: underline; text-underline-offset: 3px; }
          dialog {
            width: min(460px, 100% - 28px); max-height: calc(100dvh - 28px);
            margin: auto; padding: 0; overscroll-behavior: contain;
            background: var(--credit-panel, #1e1f20); color: var(--credit-text, #f4f3ef);
            border: 1px solid color-mix(in srgb, currentColor 18%, transparent);
            border-radius: 16px; box-shadow: 0 24px 80px #0006;
            font: 400 15px/1.55 system-ui, sans-serif; text-align: left; letter-spacing: normal;
          }
          dialog::backdrop { background: rgb(5 6 12 / 72%); }
          article { padding: clamp(18px, 5vw, 28px); }
          form { position: absolute; top: 10px; right: 10px; }
          .close { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 50%; }
          .close:hover { background: color-mix(in srgb, currentColor 10%, transparent); }
          header, footer { display: flex; align-items: center; gap: 16px; }
          header { padding-right: 28px; margin-bottom: 18px; }
          header picture { width: clamp(48px, 15vw, 68px); }
          h2, h3, p { margin: 0; }
          h2 { font-size: clamp(20px, 5vw, 24px); letter-spacing: -.04em; line-height: 1.15; }
          header span { display: block; margin-top: 4px; color: var(--accent-color); font-size: 14px; line-height: 1.35; text-wrap: balance; }
          h3 { margin: 20px 0 4px; font-size: 17px; letter-spacing: -.02em; }
          p { color: color-mix(in srgb, currentColor 84%, transparent); }
          a { color: var(--accent-color); font-weight: 600; text-underline-offset: 3px; }
          footer { flex-wrap: wrap; margin-top: 20px; gap: 10px 20px; font-size: 14px; }
          .email { padding: 10px 14px; border-radius: 8px; background: var(--accent-color); color: var(--credit-panel, #1e1f20); text-decoration: none; }
          nav {
            display: flex; justify-content: space-between; flex-wrap: wrap; gap: 4px 8px; margin-top: 20px; padding-top: 12px;
            border-top: 1px solid color-mix(in srgb, currentColor 16%, transparent);
          }
          nav a { padding-block: 6px; color: inherit; font-size: clamp(12px, 3.5vw, 14px); }
          @media print { :host { display: none; } }
        </style>
      `
      const dialog = root.querySelector('dialog')
      root.querySelector('.byline').addEventListener('click', () => {
        root.getElementById('project').textContent = this.getAttribute('project')
        root.getElementById('reason').textContent = this.getAttribute('reason')
        dialog.showModal()
      })
    }

    attributeChangedCallback(name, previous, avatar) {
      // Resolve relative URLs against the project page, including its deployment path.
      for (const image of this.shadowRoot.querySelectorAll('img')) {
        if (avatar) image.src = avatar
        else image.removeAttribute('src')
      }
    }
  })
}
