# chromium-policy-formula

A Salt formula with a SUSE Multi-Linux Manager (MLM) / Uyuni form that manages
**Chromium-family enterprise policies** - Google Chrome, Chromium and Microsoft
Edge - on Linux. One formula configures any combination of the three browsers on
a host from a single form.

## What it does

Chromium-based browsers read enterprise policy from a *directory* of flat JSON
files (no `{"policies": ...}` wrapper - that is Firefox-only), split into:

- `managed/`     - enforced, users cannot change.
- `recommended/` - defaults users may override.

This formula assembles one shared "common" policy set plus optional
vendor-specific keys, then writes a flat JSON file into each enabled browser's
policy directory at the chosen level:

- Chrome:   `/etc/opt/chrome/policies/<level>/<filename>`
- Chromium: `/etc/chromium/policies/<level>/<filename>` (most distro-variable path; openSUSE uses `/etc/chromium`)
- Edge:     `/etc/opt/edge/policies/<level>/<filename>`

Chrome and Chromium share the same policy schema, so they receive identical
common policy and differ only by directory (plus Chrome-only keys). Edge uses
the same mechanism but adds its own catalogue, so it receives the common policy
plus an Edge-specific group.

Covered common policies: a privacy baseline (`MetricsReportingEnabled`,
`UrlKeyedAnonymizedDataCollectionEnabled`, `SearchSuggestEnabled`,
`SpellCheckServiceEnabled`, `SafeBrowsingProtectionLevel`), plus opt-in groups
for startup/homepage, browsing controls (`PasswordManagerEnabled`, `SyncDisabled`,
`IncognitoModeAvailability`, `DeveloperToolsAvailability`, `BrowserSignin`, ...),
DNS over HTTPS (`DnsOverHttpsMode` / `DnsOverHttpsTemplates`), integrated
Kerberos/SPNEGO auth (`AuthServerAllowlist`, `AuthNegotiateDelegateAllowlist`,
...), default search, force-installed extensions (`ExtensionSettings`), and
managed bookmarks (`ManagedBookmarks`). Chrome-only:
`CloudManagementEnrollmentToken`. Edge-only: `PersonalizationReportingEnabled`,
`HubsSidebarEnabled`, `NewTabPageBingChatEnabled`,
`SpotlightExperiencesAndRecommendationsEnabled`, `ShowRecommendationsEnabled`,
`EdgeCollectionsEnabled`, `EdgeShoppingAssistantEnabled`, `EdgeWorkspacesEnabled`.

## Layout

```
chromium-policy-formula/
|-- states/
|   |-- init.sls     # loops over enabled vendors; writes the flat policy file per vendor
|   |-- map.jinja    # shared assembly: builds the flat per-vendor dicts + target list from pillar
|-- metadata/
|   |-- form.yml     # the MLM/Uyuni form (maps to pillar chromium:...)
|   |-- metadata.yml # formula description and UI grouping
|   |-- pillar.example
|-- samples/
|-- LICENSE
|-- README.md
```

## Build (OBS)

Grab the RPMs from https://build.opensuse.org/package/show/home:mge1512:zoda/chromium-policy-formula

## Deploy on MLM 5.x

The MLM 5.x server is a container with an ephemeral filesystem, so install the
formula so it survives restarts and upgrades:

- Recommended: build a derived server image that installs the signed RPM.
- Lab / quick test (non-persistent): copy into the running container, e.g.

```
tar -C /tmp -xzf chromium-policy-formula-0.1.0.tar.gz
mgrctl cp /tmp/chromium-policy-formula-0.1.0/states \
  server:/usr/share/susemanager/formulas/states/chromium-policy
mgrctl cp /tmp/chromium-policy-formula-0.1.0/metadata \
  server:/usr/share/susemanager/formulas/metadata/chromium-policy
```

Then in the Web UI assign the formula to a system or group (Formulas tab),
fill in the form, save, and apply the highstate.

## Verify

On the client, open `chrome://policy` (Chrome/Chromium) or `edge://policy`
(Edge), reload policies, and confirm the values are applied with status OK.

## Notes and limitations

- `policy_level` applies to the whole set written by this formula. Mixing
  managed and recommended policies in one run is not supported in this version;
  if you need both, that is a future enhancement (a per-policy level or a second
  recommended group).
- A single file per vendor is written (default `zoda.json`). Browsers merge all
  JSON files in the directory, so the distinctive name keeps this formula out of
  the way of anything else dropping policy there. Do not set the same policy in
  more than one file.
- Sovereignty watch-point: extension `update_url` defaults to the Chrome Web
  Store; a sovereign deployment self-hosts the `.crx` and points `update_url`
  there.
- The Chromium directory path varies by distribution. The default
  `/etc/chromium` matches openSUSE; override `chromium_policy_dir` if needed.
- Some policies are recommended-only and will error if placed in `managed/`;
  check the vendor policy reference if a specific policy does not apply.
