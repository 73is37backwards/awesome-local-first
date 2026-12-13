# Web catalogue v0.4.0

Static Astro site. The sole source of catalogue data is ../data/entries.json.
All entries are rendered to HTML at build time; search and filters work locally
in the browser. English/Russian and light/dark preferences are stored on device.
No account, analytics, CDN fonts or backend. Version 0.2.0 adds static project pages, related projects, relevance and recent-activity sorting, local favorites, and shareable comparison of up to four projects. Version 0.3.0 adds content-verified PWA offline snapshots, install manifest, local collections and JSON backup/merge. Version 0.4.0 adds static category pages, shareable public filters, filtered JSON/CSV export and a sitemap. Favorites and collections are never included in search links; exporting filtered results is an explicit action. Offline use requires one successful online load and the ready indicator. Browser storage eviction may remove cached pages or user data; export backups regularly. External project and evidence links still require a network. Install availability depends on the browser.

## Development

From the repository root:

    cd site
    npm install
    npm run dev
    npm test
    npm run build
    python check_build.py
    npm run preview

Requires Node.js 22 and Python 3.12 for the build smoke test.
The site is served under /awesome-local-first/. Test offline behavior with npm run preview on localhost (not the development server), wait for the offline-ready indicator, then disable network and open catalogue, comparison and collections. Updates activate after tabs close or through the update button. The build requires Python for PWA generation. Dependency lockfile is not yet
committed; npm install resolves the supported Astro 5 range.

## Publishing

In repository Settings → Pages → Build and deployment, select GitHub Actions
as the source, then run the Web catalogue workflow on main. Builds validate
the existing catalogue before publishing. The workflow runs on main pushes,
manual dispatch and daily to pick up automated catalogue changes.

Expected URL: https://onmaynec.github.io/awesome-local-first/

Pull requests build and verify the site but never deploy. The existing README
generation and validation remain unchanged. For data updates, edit the JSON
and regenerate both README files as before.
