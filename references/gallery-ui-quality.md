# Gallery UI and motion quality

The shipped assets/gallery-ui folder is the working reference implementation, not a mock-up. It contains the HTML shell, CSS and interaction code used by the live gallery. Catalogue data is separate; preserve canonical IDs and existing share links.

Start with the screen's job and primary action: choose a look, inspect its real motion, compare input needs and hand a durable selection back to the video conversation. Keep Beep's charcoal/lime tokens. Use visible labels, a short hierarchy, useful collections, readable body text and restrained surfaces. Explain content inputs in the browsing flow; keep native/runtime details behind disclosure.

Collection, search, view and selection state belong in the URL. A URL selection overrides saved browser state. Store selections only as an optional convenience; denied storage must not break browsing. Choosing a reference must not reset a playing video. Main treatments, art directions, renderer checks and motion details need distinct labels.

Use native buttons, selects and dialogs. Modal preview/comparison must trap keyboard focus, close on Escape, pause media and return focus. Keep selection counts, pressed states and copied/error feedback perceivable. Provide empty-result recovery, missing-media retry, clipboard fallback and navigation after a selected card is removed. No automatic media playback on load or hidden account actions.

Use the bundled motion-tokens.json: quick feedback, small distances and clear causality. Prefer opacity/transform and avoid layout thrashing or long cascades. Do not reanimate the whole grid for one selection. Reduce motion when requested; user controls must remain immediate.

Check 320, 390, 768, 1024 and 1440 px. Inspect real screenshots of browsing, a full preview and comparison. Verify keyboard, reduced motion, blocked storage, denied clipboard, failed media, search relevance, URL reload and persistence. Run an automated accessibility scan, then manually review the states it cannot judge. A zero-violation scan is useful evidence, not a guarantee of complete accessibility.

The live implementation has no framework/CDN requirement, supports all 652 canonical entries and 40 fresh tests, and loads previews on demand. Keep source updates versioned and run the behavioral gallery test after meaningful changes. Preserve an older user selection even when a new UI is shipped.
