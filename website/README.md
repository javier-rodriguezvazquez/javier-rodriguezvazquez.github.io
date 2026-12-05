# Research website

The published pages in this directory are plain HTML, CSS and JavaScript. GitHub Pages serves the checked-in files. The existing workflow overlays them on the Hugo output to preserve older routes and assets.

To update the publication catalogue, edit `data/publications.json` and run `python3 tools/build.py` from this directory. Commit the regenerated files with the source changes. The generator is optional when editing or previewing the static HTML directly. No Python runtime is needed to deploy or use the new pages.

The scanner paper is linked to its published figure. Its figure reuse and Javier's specific contribution to the paper can be added when confirmed.
