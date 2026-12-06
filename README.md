# Investment Council Template (v0.1)

A starter kit for a **study-only "investment council"** built on [Grok Bot](https://grok.com): four persona bots (Graham, Buffett, Lynch, Marks) debate one company, a **moderator** runs the session without opinions, and an **evidence officer** checks every factual claim against sources.

> ⚠️ **Observation and study only. Not investment advice.** Personas are educational approximations of publicly known thinking styles. They are not the real people and are not endorsed by them. See [Disclaimer](#disclaimer).

한국어 요약은 [아래](#한국어-요약)에 있습니다.

## What it is
- 4 persona prompts that each reason from a different framework (margin of safety, durable business quality, story-vs-numbers, cycles and risk).
- A **moderator** protocol: neutral brief → fixed rounds → word limits → summary in a fixed format. Unresolved disagreement is a valid result.
- An **evidence officer** that rates sources (A primary / B secondary / C unverified) and returns verdicts per claim.
- An optional **local RAG** layer so each persona can ground answers in sources *you* supply.
- A persona **template** so you can clone any other thinker.

## Architecture
```mermaid
flowchart LR
    U([You: company + question]) --> M[Moderator]
    M -->|neutral brief| B[(Brief)]
    B --> G[Graham]
    B --> W[Buffett]
    B --> L[Lynch]
    B --> K[Marks]
    G & W & L & K -->|claims| E[Evidence Officer]
    E -->|verdicts: supported / needs more / rejected| M
    R[(Your local sources: rag/)] -.retrieve.-> G & W & L & K
    R -.primary docs.-> E
    M --> S([Debate Brief: agreements, disagreements, gaps])
```

## Setup (5 lines)
1. Clone or download this repo.
2. In Grok Bot, create 6 bots: Graham, Buffett, Lynch, Marks, Moderator, Evidence Officer.
3. Paste the **"Bot instructions"** block from each `PERSONA.md` / `MODERATOR.md` / `EVIDENCE_OFFICER.md` into the matching bot.
4. (Optional) Put your own `.txt`/`.md` sources in `rag/<persona>/sources/` and run `python rag/scripts/build_index.py --all`.
5. Tell the moderator: *"Run a council on <company>, scope <question>"* (see `examples/sample-brief.md`).

How the bots talk to each other depends on your Grok Bot setup (a shared room, or the moderator relaying text). If you can't connect them, paste the moderator's brief into each persona bot in turn and paste the answers back.

## How a debate round works
1. **Brief:** the moderator posts a one-page neutral brief; every fact has a source and date, guesses are `INFER`, holes are `GAP`.
2. **Openings:** each persona gives a ≤150-word view and its filter results (pass / fail / unknown).
3. **Claims check:** the evidence officer rates each factual claim.
4. **Prompts:** the moderator asks 2–4 questions about the real tensions; each persona answers from its own framework.
5. **Rebuttal:** each persona names one agreement and one disagreement with another.
6. **Close:** each states "what would change my view".
7. **Summary:** the moderator publishes agreements, disagreements, filter scoreboard, evidence status, gaps, and follow-ups.

Details: [`moderator/MODERATOR.md`](moderator/MODERATOR.md), [`evidence/EVIDENCE_OFFICER.md`](evidence/EVIDENCE_OFFICER.md).

## Folder layout
```
.
├── README.md
├── LICENSE                       # MIT
├── .gitignore                    # ignores rag sources/indexes, .env, keys
├── personas/
│   ├── _TEMPLATE.md              # clone anyone
│   ├── graham/PERSONA.md
│   ├── buffett/PERSONA.md
│   ├── lynch/PERSONA.md
│   └── marks/PERSONA.md
├── moderator/MODERATOR.md        # role prompt, protocol, output format
├── evidence/EVIDENCE_OFFICER.md  # role prompt, verdicts, claim-check format
├── rag/
│   ├── README.md                 # how to add and index your own sources
│   └── scripts/{build_index.py,query.py}
└── examples/sample-brief.md      # EXAMPLE DATA only
```

## Persona structure
Each persona file has the same sections: value hierarchy, core concepts, causal reasoning, critical filters, evidence-level transparency, retrieval, debate behaviour, and a "never" list. It clones *how someone reasons*, not their voice. All text is paraphrased; no book text is included.

## Related: persona learning bot
Want a fifth seat for someone these four don't cover? The sibling [persona-learning-bot-template](../persona-learning-bot-template/)
learns an **anonymous** public figure's concepts from their videos and posts into a graph + vector index, derives a versioned
principles file with sources, tracks the time-bound watch points they state, and can export a ready-made `PERSONA.md` in this
template's format (`python -m plb export-persona`). Company facts still go through the evidence officer; the learned seat only
supplies a way of looking at them. Integration guide: `persona-learning-bot-template/docs/integration-investment-council.md`.

## Limitations
- **Not the real people.** Clones built from public ideas can be wrong, oversimplified, or outdated.
- **LLM output can be wrong.** Numbers and sources must be verified; the evidence officer reduces but doesn't eliminate errors.
- **No data feed included.** Bring your own market-data and filings source; the template never invents numbers (`N/A (reason)` instead).
- **No sources included.** RAG works only with material you legally own and add yourself.
- **Single-company, point-in-time.** It doesn't track portfolios, size positions, or time markets.
- **v0.1:** prompts are untuned and the retrieval scripts are minimal.

## Disclaimer
This project is for education and research. It is not investment, legal, tax, or financial advice and does not recommend buying, selling, or holding any security. Personas are fictionalised study aids, not the real individuals, and are not affiliated with or endorsed by them or their firms. Any company names in examples are for format illustration only, and example data is invented. You are responsible for your own decisions. The software is provided "as is" under the MIT License.

## License
MIT © 2026 Junwoo Son

---

## 한국어 요약
**투자협의체 템플릿 (v0.1)** — Grok Bot에서 쓰는 *학습 전용* 투자 토론 키트입니다.

- 네 명의 페르소나(그레이엄·버핏·린치·막스)가 한 종목을 각자의 틀로 토론합니다.
- **사회자**는 의견 없이 진행만 하고, **증거관**은 주장마다 출처를 확인해 판정합니다(근거 있음 / 추가 필요 / 거부).
- 모든 사실에는 출처와 날짜, 추측은 `INFER`, 정보 부족은 `GAP`으로 표시합니다.
- 각자 자료(책·공시)는 직접 `rag/<persona>/sources/`에 넣어 쓰며, 이 저장소에는 포함돼 있지 않습니다.
- 다섯 번째 자리가 필요하면 자매 템플릿 *persona-learning-bot-template*으로 익명 인물을 학습시켜 `PERSONA.md`로 내보낼 수 있습니다.
- 시작: 봇 6개 만들기 → 각 `*.md`의 "Bot instructions"를 붙여넣기 → 사회자에게 종목과 질문 전달.

⚠️ **투자 권유가 아닙니다.** 관찰·학습 목적이며, 페르소나는 실제 인물이 아닙니다.
