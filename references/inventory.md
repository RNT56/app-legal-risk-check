# Build an evidence map before writing copy

## Boundaries and discovery

Make a list of the supplied projects and deployable surfaces. Record the revision, build flags, environment, language, audience, intended markets, domain or app identifier, operator, seller of record, editorial owner and relevant dates. Distinguish a prototype, publicly reachable preview, production service, self-hosted distribution and managed instance. Identify business versus consumer use from contracts and actual access. A login, VPN, noindex flag, language or private repository does not settle legal scope.

Read project instructions and documented behavior, then inspect the implementation. Prefer routes and handlers over assumptions from the dependency list. Trace dynamically loaded code, CMS and user content, tag managers, mobile entitlements, app manifests, generated builds, CDN defaults, service workers and remote feature flags. Record all unreachable admin settings. Never execute arbitrary project hooks or read live customer rows, private keys or secret values for discovery. Use configuration names, approved settings exports, schemas, stubs and synthetic traces. Exclude private evidence from public repos, issue comments, screenshots and provider prompts.

Inventory the following surfaces with a reason for every exclusion.

- **Visitor and content.** Forms and inquiry handling, quote builders, booking, links versus embeds, ad and affiliate placements, social previews, dynamic images, maps, local and remote fonts, search, newsletter, audio, video, editorial content, creators and rights. Inspect 404, offline, language, auth and embedded views. Check what actually loads before interaction.
- **Access.** Anonymous, applicant, signed-in, child, guardian, staff, operator, tenant admin, support, service account, external integrations and revoked users. Document read, create, export, share, moderate, delete and impersonation rights per record type. Include OAuth scopes, refresh, passkeys, invitations, recovery, remote tools and API clients. Test same-tenant and cross-account visibility only on disposable fixtures.
- **Storage.** Cookies, local/session storage, IndexedDB, pixels, fingerprinting, app identifiers, push, OS permissions, local databases, synchronized stores and cached files. Record key/category, purpose, trigger, party, access, lifetime and removal. Separate necessary state from optional choices.
- **Server.** API entry, background jobs, database, replicas, debugging and audit logs, IP handling, reverse proxy, DNS/CDN, mail delivery, error tracking, analytics, backups, subprocessors, support and non-EEA access. Check manual exports and breach/restore processes. A browser trace misses server forwarding. A local database does not rule out cloud processing.
- **Sensitive domains.** Financial records and watchlists, health, biometric identification, minors, communications, employee records, private documents, location, identifiers, moderation, open publishing, purchases and subscriptions. Determine actual categories rather than treating every sensitive business record as GDPR Article 9 data.
- **AI and derived data.** Explicit submissions versus automatic jobs, model/provider selection and keys, prompt assembly, attachment extraction, embeddings, retrieval, model outputs, inference, logs, abuse review, training controls, region, retention, remote connectors, human review and deletion. Verify terms for the actual product and account tier. Never promise zero retention without evidence.

## Keep a private ledger

One row per purpose and materially different path. Capture an opaque flow ID, feature/trigger, user role and affected people, direct or indirect source, data fields/categories, endpoint or store, read/write access, purpose, legal basis and condition, device rule, controller/processor, recipients, onward chain, country/access/transfer safeguard, retention start and expiry including backups, controls/revocation, locales and page sections, evidence location, observation date and owner. Mark unknowns explicitly. Keep raw values out. Link each row to a test and legal source. Compare routes to rows and rows to published sections. Maintain a separate gap list for third-party settings and policy decisions.

Use this sequence for common project shapes. Treat examples as questions, never as operator facts.

| Project shape | Trace and verify |
| --- | --- |
| Public portfolio, studio, preview or storefront | Distinguish blank demo forms from real submissions. Test no-script fallback, mail forwarding, logs, cookie-free analytics claims, booking embeds and whether a quote creates a binding contract. |
| Research journal, portfolio calculator and private account | Separate public reading, local calculation, account holdings, quotes, background feed queries, optional AI analysis, third-party tools and publication of drafts. Determine whether identifiers or holdings cross each boundary. Check editorial and regulated-finance review separately. |
| Document management or OCR | Trace original, thumbnail, OCR text, approval history, search index, audit trail, shared download, export, deletion and recovery. Separate customer-controller data, operator billing and supplier support. Verify local versus remote OCR. |
| Native wallet or local-first client | Trace on-device keys without accessing them, network peers, public identifiers, wallet telemetry, exchange rates, notifications and OS backup. Distinguish software distribution from custody or payment activity. Reconcile store privacy declarations. |
| Family chat or AI assistant | Check age and role policies, private storage, upstream model calls, history visibility, deletion and feature-specific parental flows. Private network transport alone proves little about provider retention. |
| Game, engine, gallery and community | Separate offline runtime, accounts, chat and matchmaking, crash reports, mods, streaming, user assets, licensed fonts/music, virtual goods, purchases, reviews, minors and publishing terms. Check each distribution channel. |

When implementation, operator account and public wording conflict, preserve the contradiction. A vendor being installed is not proof of activation. A clean trace on one page cannot clear unrelated routes.
