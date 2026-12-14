# Route Pairs

A small planning application extending Bhattacharya, Bellini, Ristenpart and Dell's *Evaluating Ongoing Access Attacks on the Web* (CCS2026).

[Interactive planner](https://harsh23kashyap.github.io/route-pairs/) · [Paper](https://nixdell.com/papers/2026-ongoing-access-attacks.pdf) · [Released data](https://doi.org/10.5281/zenodo.22710708)

Under an authored limit of three access-route instances per scenario, exact plans cover all136 unordered pairs across20 released historical service inventories in60 scenarios. Fixed greedy uses65; pair-by-pair uses138. An independent degree-incidence lower bound proves every exact plan minimum under this rule. These are checklist counts, not executed security tests, current vulnerability findings, elapsed-work savings or security certificates.

The desk explores every plan, replays coverage, explains which scenarios cover a chosen pair, accepts1–7 abstract owned-system labels, and exports a checklist with local review notes. Checking a box records review of the plan, never a test outcome.

## Reproduce

Python3standard library and Node are sufficient:

```sh
python analyze.py results/reproduced
python check.py results/reproduced
python check_site.py
node check_web.mjs
python verify_release.py
python -m http.server 4632 --directory website
```

Read PROTOCOL.md for the frozen design and FINDINGS.md for results and limitations. FREEZE.json seals10 inputs. First/fresh saved analyses are byte-identical; the independent checker verifies338 scenario rows. Source CSV bytes retain their original line endings and published CC-BY4.0 attribution in data/source/ATTRIBUTION.md. No private accounts or source-paper code are used.

The paper was read completely through its public web-reader representation, including references and appendices. Local PDF retrieval/export failed; no local PDF hash or figure-pixel inspection is claimed. QA.md records observed interface checks and manual gaps.
