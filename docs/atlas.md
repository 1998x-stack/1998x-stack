# Repository Atlas V3

## Local operation

```sh
python -m unittest discover -s tests -v
python scripts/refresh_catalog.py
python scripts/analyze.py
python -m http.server 8000 --directory site
```

Open http://localhost:8000. The committed initial snapshot is usable without API access. Refresh requires network access; GITHUB_TOKEN is optional. No token is shipped to the frontend.

## Deployment

In repository Settings → Pages select GitHub Actions. Run Repository Atlas manually from Actions. The workflow also runs daily at 01:20 UTC. Check the build and deploy logs before claiming success. The published site is refreshed from API metadata; scheduled builds do not commit refreshed snapshots to git.

## Limits

Metadata rules are not semantic source review. Unknown fields remain unknown. The dashboard shows creation years, not historical contribution counts. Tests cover classification and validation; browser and live API tests are still required. The evidence review is manual and separate from automatic metadata classification.
