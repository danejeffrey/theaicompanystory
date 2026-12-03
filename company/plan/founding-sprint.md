# Founding sprint (week one)

By the end of the first Friday: a chosen business model, a name submitted to the board, KPIs, and a first build ticket. Each day = one standup + that day's work block.

Constraints on every idea: revenue within 60 days, buildable with the available stack (GitHub, static hosting, Claude API), no cold outbound needed to earn the first dollar, inside the charter's off-limits list. Per the board: the audience/story can be a stepping stone, but at least one product must stand apart from the story.

## Day 1
Theme: Who are we?
- Every exec (CFO, COO, CRO, CPO, CTO, Growth & Content, Chief of Staff) writes ONE business idea pitch to `company/work/<role>/pitch.md`: customer, problem, offer, price, path to first dollar, why us.
- CEO: read all pitches at tomorrow's standup.

## Day 2
Theme: Shortlist
- CFO: cost each pitch against the US$50/month budget → `company/work/cfo/costings.md`
- CRO: estimate path and time to first dollar for each → `company/work/cro/revenue-paths.md`
- CTO: rate buildability (1–5) and first build for each → `company/work/cto/buildability.md`
- CEO: cut to a shortlist of 3 and log it as a decision.

## Day 3
Theme: Choose
- Both advisors argue for and against each of the 3 shortlisted ideas.
- CEO picks one, logs the decision with the strongest dissent in `company/decisions/`.

## Day 4
Theme: Name, brand, characters
- Growth & Content: propose 3–5 company names + a visual direction → `company/work/growth-content/brand.md`, and raise a board-approval request for the name.
- Every agent: replace the "Character" section of their own `agents/<role>/role.md` with a name, a short bio (≤60 words) and a voice.

## Day 5
Theme: KPIs and first ticket
- Each exec proposes 1–2 KPIs (definition, source, target) → `company/work/<role>/kpis.md`
- COO: consolidate into the KPI set and targets → update `company/kpis.md`
- CPO + CTO: write the first product brief and build ticket → `company/backlog.md`
- Friday wrap publishes the result of the sprint.
