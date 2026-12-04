# FreeQR

Client-side static QR code generator — private, permanent codes with no redirects.

**Live:** [https://freeqr.othrys.be](https://freeqr.othrys.be)

## How it works

FreeQR runs entirely in your browser. Your text, URLs, Wi‑Fi credentials, and other payloads are encoded locally; nothing is uploaded to a server. No account is required. The app does not use tracking cookies.

## Run locally

Node.js 22.12+ (or 24 LTS) and npm are recommended.

```sh
npm ci
npm run dev
```

Other useful scripts: `npm run typecheck`, `npm test`, `npm run build`, `npm run preview`.

On Windows with PowerShell script execution disabled, use `npm.cmd` instead of `npm`.

The production build outputs to `dist/`; serve that folder from any static host.