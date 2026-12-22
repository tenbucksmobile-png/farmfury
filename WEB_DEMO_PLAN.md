# Farm Fury Cannonfire - Website demo (Meadow Ruins)

Branch `web-demo`, worktree folder `Desktop\FarmFury_Technical\FarmFury_Cannonfire_Web` (created 2026-11-18 from
`align-franchise-ui` at `7456c87`). The mobile game stays in `Desktop\FarmFury`; nothing here is merged back. Bring a
mobile fix over with `git cherry-pick <sha>`. Modelled on Stampede's (`FarmFury_Stampede_Web`) and Arcade's web demos.

Goal: a free demo at **www.farmfurygames.com/play/cannonfire/** - Meadow Ruins' 18 levels (L01-L18, the Commander).

## What this branch changes

- **No store / ads / analytics:** the packages stay installed (the vendored `com.farmfury.core` references LevelPlay and
  UGS Analytics in its asmdef - never edit it), but `GameManager.Awake` destroys IAPManager / AdManager /
  AnalyticsManager before their Start (where they connect) and WebDemoBuilder removes them from the scene. With no
  AdManager, Double Coins never shows and the revive prompt's Watch Ad is dimmed; the 5-coin revive works.
- **Meadow Ruins only:** `Core/WebDemo.cs`; `SaveManager.IsWorldUnlocked` = Meadow Ruins only, `IsWorldPurchased` =
  false. World Select shows all nine badges bright (`UI/Flow/WorldSelectScreen.cs` reports the others as
  unlocked + paid so they sort after Meadow Ruins); tapping one opens `UI/Flow/FullGameScreen.cs` ("<World> is in
  the full game", GET IT ON THE APP STORE and GET IT ON GOOGLE PLAY, behind the parental gate). Beating the Commander
  (L18): Level Complete's play button opens the same panel ("You cleared Meadow Ruins!"), then World Select - no World
  Unlocked page, no New Worlds promo.
- **Animals:** the real game's Meadow Ruins rules (Cluck; Bessie after 1 level). The other six read "FULL GAME / Joins in
  <World>" on Character Select (user's choice 2026-11-18).
- **Hidden:** the landing Exit button, the HUD Locker (the character switch takes its place), Leaderboards in Settings,
  the Results shop promo cards and Level Failed's Shop sign. The settings cog opens Settings directly (no Shop /
  merch / cross-promo hub). Coins stay (revive costs coins).
- **Trim (`Editor/WebDemoBuilder.cs`, menu FarmFury > Web Demo):** "Trim To Meadow Ruins" keeps only Meadow Ruins'
  levels in GameManager, removes the store/ads/analytics components, and clears every scene / prefab reference to an
  asset whose path is another world's (`OtherWorldArt` regex) or a cosmetic, plus the other worlds' WorldData menu art
  (badges kept). "Apply Web Size Settings" = Stampede's WebGL overrides (actors 256, sprites 512, backdrops 2048;
  crunched DXT5 or ASTC; AAC audio), splash off, stripping High, IL2CPP optimise for size. "Build Website" does both
  and builds `unity/Builds/Website` with the `CannonfireEmbed` template (full-window page for an iframe, loading bar,
  "turn your phone sideways", postMessage `{source:"farmfury-cannonfire", ...}`), gzip + decompression fallback, no
  hashed names (they loop 6000.5.6f1's WebGL build) - index.html stamps `?v=<UTC build time>` on its Build/ links.

## Working rules

- Never run Wire Scene References / Generate All Level Data here without re-running Trim (Build Website trims anyway).
- Batch build: `Unity.exe -batchmode -quit -buildTarget WebGL -projectPath <worktree>\unity -executeMethod WebDemoBuilder.BuildWebsite`.

## Upload (cPanel, same host as Arcade / Stampede)

Zip the *contents* of `unity/Builds/Website` (index.html + Build/). Create `public_html/play/cannonfire/` (lowercase -
the server is case-sensitive), upload the zip into that folder, Extract there, delete the zip. **Never extract into
`public_html/play/`** (Arcade's forward page) or another game's folder. Check
`https://www.farmfurygames.com/play/cannonfire/` and one file under `Build/` return 200; hard-refresh (the host caches a day).

## Progress

- 2026-11-18: branch, Meadow-only flow, Full Game panel, trim/build tools, embed template written.
- 2026-11-18 (later): website build works - 31.5 MB (data 21.3 MB + wasm 11.6 MB; the wasm is bigger than Stampede's
  7.1 MB because LevelPlay / IAP / UGS code stays compiled in). Trim removed 142 other-world levels, ~500 references.
  Tested in headless Edge (DevTools protocol, 1280x720): title -> landing (Play + cog, no Exit) -> World Select (Meadow
  Ruins centred) -> Watermill Village opens the Full Game panel -> Level Select (17 + boss) -> Character Select (Cluck;
  Bessie "clear 1 level"; the rest FULL GAME) -> W1_L01 plays (tutorial hint, a shot fired, next Cluck loaded) -> Pause
  -> Settings (Sound / Story / Policies). **Local testing gotcha:** this PC's antivirus cuts off Edge's download of
  `Website.framework.js.unityweb` from a plain local server ("unityFramework is not defined"); serving the .unityweb
  files with `Content-Encoding: gzip` works. Upload zip: `unity/Builds/farmfury-cannonfire-web.zip`. Not yet uploaded.
  Polish: the Full Game panel's body text is faint over the bright backdrop.

## CrazyGames version (branch `crazygames`, on top of `web-demo`)

- CrazyGames Unity SDK in `Assets/CrazySDK` + `Assets/Plugins/crazySDK.jslib` (Demo folder left out). Its asmdefs and
  jslib compile only with the define `CRAZYGAMES`, which `WebDemoBuilder.BuildCrazyGames` sets for the build and then
  removes (the SDK's site lock would freeze the game on any other site).
- `Core/CrazyGamesBridge.cs`: SDK init, gameplayStart / gameplayStop when play starts / pauses, happyTime on 3 stars.
- `WebDemo.Portal` (true with CRAZYGAMES): the Full Game panel has no store buttons (CrazyGames forbids store links).
- Build: `-executeMethod WebDemoBuilder.BuildCrazyGames` -> `unity/Builds/CrazyGames` (gzip, no decompression
  fallback, Default template); zip its contents as `unity/Builds/farmfury-cannonfire-crazygames.zip`. Built 2026-12-22,
  31.6 MB, tested on localhost with `?sdk_debug=true`.
- Keep website-only changes on `web-demo` and merge them in here: `git merge web-demo`.
