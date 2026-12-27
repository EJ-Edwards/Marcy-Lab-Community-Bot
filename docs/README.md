# Marcy Community Bot — EJ’s page

Open `index.html` in a browser. Keep the `assets` folder and `styles.css` beside it. No Discord token or server is needed.

## Make it yours

1. Open `index.html` in a text editor. Find `<!-- About me -->` and edit the paragraph starting with “I’m a software engineering fellow”. Save and refresh the browser.
2. Find `<!-- Credits -->`. To thank someone, copy a `<div>` inside the `<dl>` list, change the role in `<dt>`, then edit the name and link in `<dd>`.
3. Try resizing the browser. The intro stacks by default; `md:grid-cols-[1.26fr_1fr]` turns it into two columns on wider screens.

## Change the design

Text and link edits work immediately. To add new Tailwind classes, change the palette in `tailwind.config.js`, or edit shared rules in `input.css`, install Node.js and run this in the folder containing `index.html`:

```sh
npx tailwindcss@3.4.17 -i input.css -o styles.css --minify --watch
```

For example, change `paper` to `#ffffff`, save, then refresh to compare white with cream. Press Ctrl+C to stop the watcher. Don't edit the generated `styles.css` directly.

The logo comes from the [Marcy Lab Community Bot project](https://github.com/EJ-Edwards/Marcy-Lab-Community-Bot). DM Sans and DM Serif Display are bundled with their licenses in `assets`.
