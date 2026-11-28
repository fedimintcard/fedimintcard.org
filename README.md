# fedimintcard.org

The website for Fedimint Card, an experimental JavaCard that holds the spend keys for
Fedimint ecash notes and pays by tap.

The seven public pages and the 404 page are static HTML in `dist/`. Downloads and Fund also use JavaScript for their interactive controls. Edit the shared header and footer in `scripts/navigation.html`, then run `python3 scripts/sync-navigation.py`. Use `python3 scripts/sync-navigation.py --check` to check all eight copies.

It is served by a
Cloudflare Worker with static assets (`wrangler.jsonc`). `worker.js` runs only for `/film/*`: it
answers byte-range requests with 206, which Safari and iOS need to play video, and Workers Caching
keeps the full file at the edge. Put showcase films in `dist/film/`. It is the same setup as
cashucard.org.

```sh
npx wrangler dev                 # local preview
npx wrangler versions upload     # preview URL, nothing published
npx wrangler deploy              # publish
```

The card art comes from the sticker renders of the card face; the font is Figtree (SIL Open
Font License, `dist/assets/fonts/OFL.txt`).

MIT licensed. Contact: hi@fedimintcard.org
