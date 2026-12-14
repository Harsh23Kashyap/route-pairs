# Route Pairs interface checks

Native in-app-browser checks, 14 December 2026:

- Selected all20 historical inventories under all4 methods (80states); complete plans cover the displayed pairs and singleton plans cover zero pairs.
- Adobe exact6versus greedy7; prefix coverage, direct scenario selection and pair-to-scenario lookup checked.
- Generated7custom labels; exact7scenarios cover21pairs. Duplicate labels rejected while retaining the previous view.
- Plan-review checkbox persisted across reload/regeneration. Planning notes save locally; Cancel restores the saved note. Replay/Stop and Next operate on prefix coverage.
- Actual browser download independently parsed:7scenarios/7vertices/21pairs; optimality flag matches bound; security_tests_executed and security_certificate are false.
- Missing study.json produced a real HTTP404 warning; restored file and Retry loading recovered.
- Phone390px seven-route view initially overflowed412px. Added grid-child min-width:0 and bounded matrix scrolling; fresh phone document width390px. Viewport restored. Desktop overview visually inspected.
- All80historical plan projections,21custom templates,7bounds and invalid labels checked in JavaScript; Python projection and all10 sealed scientific inputs pass unchanged.

Gaps: no spoken screen-reader session, full keyboard traversal, OS reduced-motion emulation, 200%zoom, print rendering or comprehensive rendered contrast audit. Semantic labels and reduced-motion guards are present but are not substitutes for these checks. No user study, account testing or runtime savings measurement.
