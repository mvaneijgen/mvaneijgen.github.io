# Shared project credits

Edit [maker-credit.js](./maker-credit.js) to change the bio, contact details, links or dialog design. Commit and push to `master`. GitHub Pages serves the same file to every project. Visitors see updates on their next page load after browser and CDN caches refresh.

## Add credits to another project

Load the script once in the page head. Place the element wherever the byline should appear.

```html
<script async src="https://mvaneijgen.nl/credits/maker-credit.js"></script>

<maker-credit
  project="My project"
  reason="I wanted a faster way to sketch an idea."
  avatar="./credits/mitchel.jpg"
  headshot
>
  <a href="https://mvaneijgen.nl/">About the maker</a>
</maker-credit>
```

Keep the image in the project. Its URL is relative to the project page. Use `headshot` for the Alloy portrait. Omit it for a square avatar like the original Colors Gravatar. The link stays usable if the script fails to load.

Set `--credit-panel`, `--credit-text` and `--credit-accent` on `maker-credit` to match the site.

## Where to change a project story

- Clip / Path uses `src/components/tool.vue`.
- Colors uses `app/components/ProjectCredit.vue`.
- Foldform and the Game Shelf use their own `index.html`.
