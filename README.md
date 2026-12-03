## GitHub activity

<p>
<a href="https://github.com/hal0000#js-contribution-activity-description">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/hal0000/hal0000/profile-activity/activity-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/hal0000/hal0000/profile-activity/activity-light.svg">
<img src="https://raw.githubusercontent.com/hal0000/hal0000/profile-activity/activity-light.svg" width="1080" alt="GitHub contribution total and daily activity over the past 365 days. Opens the GitHub activity log." />
</picture>
</a>
</p>

[Interactive activity · 365 and 90 days](https://hal0000.github.io/engineering-portfolio/#activity)

<p>
<a href="https://hal0000.github.io/engineering-portfolio/">
<picture>
<source media="(max-width: 1011px)" srcset="https://raw.githubusercontent.com/hal0000/hal0000/main/portfolio-card-compact.png">
<img src="./portfolio-card.png" width="100%" alt="Open Halil Mentes’s interactive engineering portfolio for EVE Browser, agentic engineering, and volumetric media." />
</picture>
</a>
</p>

[EVE&nbsp;Browser](#eve-browser) · [Agentic&nbsp;engineering](#agentic-engineering) · [Game&nbsp;catalogue](#game-catalogue)

## EVE Browser

**Volucap · Lead Software Engineer & Technical Architect**

I’ve owned EVE Browser engineering since March 2026, from architecture and implementation to infrastructure, device validation and releases.

I shipped product analytics in production and built creator import, previews and multi-asset media delivery. I also validated XR playback and installation upgrades on physical devices.

### Technical stack

**Product and web** · Creator package import and previews, access-controlled analytics, and product applications in React and Next.js.

**Services and data** · TypeScript, Node.js, Express, Prisma and Protobuf. Identity, subscriptions, Patreon entitlements, commerce integration and native receipt validation.

**Real-time volumetric media** · Unity/C#, native C++ codecs, URP, HLSL and ShaderLab. Protected multi-asset delivery, playback, geometry upload and physical-device profiling.

**Infrastructure and release** · MariaDB, Redis, ClickHouse, Docker, GitHub Actions, CI/CD, Cloudflare Workers, CDN and object storage.

**Client platforms** · Meta Quest, PICO, Windows and Steam PCVR, macOS, Android and iOS. Build and validation status tracked per platform.

### Agentic engineering

I built and run EVE Browser’s multi-agent delivery workflow with Codex. I own the architecture and interfaces, split work into scoped assignments, and use isolated Git worktrees when changes need separate branches. Agents pick up the current revision, project context and acceptance criteria. I review integration-sensitive changes independently and tie release decisions to the exact build, environment and test evidence.

#### EVE Browser delivery pipelines

- **Backend APIs and shared contracts** · I version Protobuf contracts, regenerate TypeScript and C# clients, and test compatibility and integration before consumers adopt new versions.
- **Creator tooling and analytics** · I validate package import, previews and codec switching in an authenticated browser against real services and object storage. I shipped access-scoped analytics for installations, audiences and commerce.
- **Databases and migrations** · I rehearse MariaDB schema changes on restored data, check row preservation through migration, rollback and reapplication, and gate deployments on the expected schema.
- **Native in-app purchases** · I implement store receipt validation, purchase and entitlement settlement, and interrupted-checkout recovery. I test receipt replay and track provider acceptance separately.
- **Volumetric codecs and GPU rendering** · I check C++ decoder output, Unity geometry uploads and GPU shaders against reference output, and use hardware profiling to isolate processing and rendering overhead.
- **Platform builds and device QA** · I track builds, device tests and store validation per target. I tested in-place upgrades on physical Quest and PICO devices and verified that a Quest upgrade preserved downloaded media.
- **CI/CD and release verification** · I promote verified backend and web revisions with GitHub Actions and Docker, then check deployed image digests, service readiness and production smoke tests.

[Engineering case study on my portfolio](https://hal0000.github.io/engineering-portfolio/#agentic)

## Game catalogue

### Storm Warfare · Janus Interactive

**Senior Game Developer · UI and tooling engineering**  
*June 2022 – May 2025*

[![Epic Games Store](https://img.shields.io/badge/Epic%20Games%20Store-30343B?logo=epicgames&logoColor=white&style=flat)](https://store.epicgames.com/en-US/p/storm-warfare-416c11) [![Steam · Coming soon](https://img.shields.io/badge/Steam%20%C2%B7%20Coming%20soon-3D4853?logo=steam&logoColor=white&style=flat)](https://stormwarfare.com/) · [Official game site](https://stormwarfare.com/)

- **Gameplay** · Designed modular, data-driven systems and state machines for turn-based multiplayer.
- **Network synchronization** · Engineered deterministic client–server synchronization for turn sequencing and consistent game state.
- **UI and production tooling** · Built reusable Unity UI and data binding, developed tools for animation and content workflows, profiled performance, and mentored junior engineers.

<img src="https://stormwarfare.com/images/site-main-welcome_v4.jpg" width="100%" alt="Official Storm Warfare key art" />

### Digitoy Games

**Game Developer · Engine, multiplayer, tools and live games**  
*November 2019 – June 2022*

- **Engine and rendering** · Contributed to the in-house C/C# engine and optimized draw calls, frame buffering and shader performance across platforms.
- **Multiplayer and tooling** · Built client–server synchronization, modular MVVM UI with data binding, and designer and animation tools.
- **Live releases** · Led development and deployment across eight live multiplayer titles, including weekly content updates and gameplay features.

#### Store catalogue

<table width="100%" aria-label="Digitoy Games store catalogue">
<thead>
<tr><td colspan="2"><a href="https://hal0000.github.io/engineering-portfolio/#digitoy">
<picture>
<source media="(max-width: 1011px)" srcset="https://raw.githubusercontent.com/hal0000/hal0000/main/digitoy-downloads-compact.png">
<img src="./digitoy-downloads.png" width="1200" alt="Seven Digitoy Games titles: 3.4M+ Google Play downloads and about 6.8M estimated across Google Play and the App Store." />
</picture>
</a></td></tr>
<tr><th scope="col" width="38%" align="left">Game · estimated downloads</th><th scope="col" width="62%" align="left">Stores and community</th></tr>
</thead>
<tbody>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/okeyextra-logo.jpg" width="36" height="36" align="middle" alt="Okey Extra logo" /> Okey Extra · <small>~2M&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.okeyextra"><img alt="Google Play, 1M+ downloads" src="https://img.shields.io/badge/Google%20Play-1M%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://apps.apple.com/tr/app/okey-extra/id990927796"><img alt="App Store" src="https://img.shields.io/badge/App%20Store-17589A?logo=appstore&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://www.facebook.com/okeyexxtra/"><img alt="Facebook" src="https://img.shields.io/badge/Facebook-214F90?logo=facebook&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/101extra-logo.jpg" width="36" height="36" align="middle" alt="101 Okey Extra logo" /> 101 Okey Extra · <small>~2M&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.yuzbirextra"><img alt="Google Play, 1M+ downloads" src="https://img.shields.io/badge/Google%20Play-1M%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://apps.apple.com/tr/app/101-y%C3%BCzbir-okey-extra/id1141423781"><img alt="App Store" src="https://img.shields.io/badge/App%20Store-17589A?logo=appstore&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://www.facebook.com/101extraokey/"><img alt="Facebook" src="https://img.shields.io/badge/Facebook-214F90?logo=facebook&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/ginrummyextra-logo.jpg" width="36" height="36" align="middle" alt="Gin Rummy Extra logo" /> Gin Rummy Extra · <small>~2M&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.ginrummy"><img alt="Google Play, 1M+ downloads" src="https://img.shields.io/badge/Google%20Play-1M%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://apps.apple.com/us/app/gin-rummy-extra-multiplayer/id1447807669"><img alt="App Store" src="https://img.shields.io/badge/App%20Store-17589A?logo=appstore&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/canokey-logo.jpg" width="36" height="36" align="middle" alt="Can Okey logo" /> Can Okey · <small>~200K&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.canokey"><img alt="Google Play, 100K+ downloads" src="https://img.shields.io/badge/Google%20Play-100K%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://www.facebook.com/0keycan/"><img alt="Facebook" src="https://img.shields.io/badge/Facebook-214F90?logo=facebook&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/pokerextra-logo.jpg" width="36" height="36" align="middle" alt="Poker Extra logo" /> Poker Extra · <small>~200K&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.pokerextra"><img alt="Google Play, 100K+ downloads" src="https://img.shields.io/badge/Google%20Play-100K%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://apps.apple.com/tr/app/poker-extra-texas-holdem/id1047562049"><img alt="App Store" src="https://img.shields.io/badge/App%20Store-17589A?logo=appstore&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/tekel-logo.jpg" width="36" height="36" align="middle" alt="Tekel Okey logo" /> Tekel Okey · <small>~200K&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.tekelokey2"><img alt="Google Play, 100K+ downloads" src="https://img.shields.io/badge/Google%20Play-100K%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
    <a href="https://apps.apple.com/tr/app/okey-tekel-okey/id681105354"><img alt="App Store" src="https://img.shields.io/badge/App%20Store-17589A?logo=appstore&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
<tr>
  <th scope="row" align="left"><img src="https://halilmentes.com/static/rakkip-logo.jpg" width="36" height="36" align="middle" alt="Rakkip Okey logo" /> Rakkip Okey · <small>~200K&nbsp;est.</small></th>
  <td>
    <a href="https://play.google.com/store/apps/details?id=com.digitoygames.rakkip"><img alt="Google Play, 100K+ downloads" src="https://img.shields.io/badge/Google%20Play-100K%2B-21603B?logo=googleplay&amp;logoColor=white&amp;style=flat" /></a>
  </td>
</tr>
</tbody>
</table>

The Google Play badges show the published per-title download bands checked on 3 December 2026. The estimates for Google Play and the App Store combined assume comparable iOS volume.

#### Game systems

- **Multiplayer and sessions** · Turn-based state machines, real-time networking, lobbies, matchmaking and session recovery.
- **Progression and live events** · Player progression, leaderboards, achievements, daily rewards, onboarding and limited-time content.
- **Economy and monetization** · Virtual currencies, shops, in-app purchase integration and rewarded ads.

## Public code

- **Unity Addressables** · Runtime loader for modular XR scenes with asset quality variants. [vCapProject](https://github.com/hal0000/vCapProject)
- **Native iOS haptics** · Swift framework for adding tactile feedback to iOS games and apps. [HapticFeedbackiOS](https://github.com/hal0000/HapticFeedbackiOS)
