# Route-pair planning extension — prospective protocol

Research question: given the released historical non-password route inventories, what is the smallest number of scenarios, each containing at most three route instances from one service, that covers every route instance and every unordered route pair? This operational test-size constraint is an authored planning assumption, not the original paper's experimental protocol.

Use all20services, preserving97discovery instances,22password variants and75non-password instances. Each service-route instance retains original CSV row ID, including Apple OTC-primary variants. Discovery inventory is primary, not success labels. Reconcile testing records with explicit aliases, and retain ambiguous matches rather than make up a variant mapping. Do not treat Wikipedia.com and.org as different services; preserve raw values and explain canonicalization.

Primary: exact minimum scenario count for each service with scenario size1..3 and all vertex/pair coverage. Candidate scenarios are every allowed subset. Use deterministic exact branch-and-bound set cover, source-order tie-break. Independently verify every selected scenario, all vertex/pair coverage, and the lower bound ceiling(n/3 × ceiling((n−1)/2)) for n≥3, with n1/2 handled separately. That bound plus a matching witness proves optimality for the observed sizes if reached; otherwise an independent exhaustive check is required, and no optimality claim until proved.

Control1: one test per route pair (plus singleton when n1); guarantees same target coverage with at most two routes per scenario. Counts are planning costs, not runtime measurements. Control2: deterministic greedy maximum uncovered-feature cover, same candidates/source ordering. Report exact-vs-greedy differences honestly even if tied; no tuned tie-break after results. No randomized baseline, no p-values or extrapolated population claim.

Secondary: coverage if only the paper's single-route scenarios are used—vertex coverage complete, pair coverage absent for services with≥2non-passwordroutes. This is an objective property of a test plan, not a claim that the authors overlooked or mislabeled their stated scope.

Useful application: select a historical service inventory or define an owned-system abstract inventory; generate/export a source-bound test checklist and coverage certificate. No testing of real service accounts or real credentials. Do not provide a live attack service. Define aliases, timestamp and source uncertainty. Use actual data graphs (inventory/pair matrix and scenario coverage), concise explanation and optionally finite coverage replay; details/limits on demand.

Hard boundary: pair coverage cannot establish security, all higher-order interactions or a successful remediation. The historical attack outcomes remain source-bound context; no new third-party vulnerability or account test. Author-provided UI steps need not be republished as operational guidance. Freeze cohort, alias policy, protocol, solver and independent checker before planning outcomes. First outputs preserved, unchanged fresh run and checks before public projection.

Status at freeze: paper/data fully read, cohort preflight and solver/checker authored; no planning outcomes executed, website or public repository created.
