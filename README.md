# SynthForge

**Turn any topic into a fine-tuning-ready dataset.**

Our entry for the [Nebius × NVIDIA Global AI Hackathon](https://nebiusglobalaihackathon.devpost.com)
— **Best Apps & Agents** track (also eligible for the **Best Use of Tavily** bonus).

## How it works

1. **You enter a topic** — e.g. "quantum error correction".
2. **Tavily** retrieves fresh, relevant sources from the live web.
3. **NVIDIA Nemotron 3 Super** (via Nebius Token Factory) generates instruction/Q&A
   pairs grounded in those sources.
4. **NVIDIA Nemotron 3 Ultra** grades every pair on accuracy, helpfulness, and
   clarity — weak pairs are rejected *with reasons*.
5. The pipeline **dedupes and balances** the survivors.
6. **You export clean JSONL**, ready for fine-tuning — plus a **quality report**
   showing kept vs. rejected examples with scores.

## Stack

- Backend: Python + FastAPI
- Frontend: React + Vite + Tailwind CSS
- Web sources: Tavily API (`tavily-python`)
- Models: NVIDIA Nemotron via Nebius Token Factory (OpenAI-compatible API)
- Export: JSONL (fine-tuning-ready)

## Quickstart

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then fill in your keys
uvicorn app.main:app --reload
```

API at http://localhost:8000 — health check: `GET /api/health`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App at http://localhost:5173 (dev proxy forwards `/api` to the backend).

## Environment variables

| Variable | Purpose | Default |
|---|---|---|
| `TAVILY_API_KEY` | Fresh web sources | empty = sources skipped |
| `NEBIUS_API_KEY` | Token Factory calls | empty = **mock mode** |
| `LLM_BASE_URL` | OpenAI-compatible endpoint | `https://api.tokenfactory.nebius.com/v1/` |
| `LLM_GENERATOR_MODEL` | Pair-generation model | `nvidia/nemotron-3-super-120b-a12b` * |
| `LLM_GRADER_MODEL` | Grading model | `nvidia/Nemotron-3-Ultra-550b-a55b` * |
| `GRADE_KEEP_THRESHOLD` | Min average score (1–5) to keep a pair | `4.0` |
| `LLM_MOCK` | `1` forces mock mode | auto when no key |

\* Verify model IDs against the live Token Factory model catalog before use.

**Mock mode:** with no API keys set, the backend runs the full pipeline end to
end (Tavily skipped, deterministic mock pairs/grades) so frontend development
never blocks on API access. Flip to real Nemotron calls by setting
`NEBIUS_API_KEY` — no code changes needed.

## API

- `POST /api/generate` — `{ "topic": "...", "num_pairs": 10 }` → `{ "job_id", "status" }`
- `GET /api/jobs/{job_id}` — status, scored pairs, quality report
- `GET /api/download/{job_id}` — JSONL file download

## Frontend vision (UI mock)

The real UI will be built against the API contract above. This is the imagined
look and flow — dark dev-tool "forge" aesthetic (near-black background, orange
accents, mono score badges).

**User journey:** `topic → live pipeline → results → quality report → download`

### Screen 1 — Forge (topic input)

```
┌──────────────────────────────────────────────────────────┐
│ 🔥 SynthForge   Turn any topic into a fine-tuning-ready… │
├──────────────────────────────────────────────────────────┤
│                                                          │
│   Turn any topic into a                                  │
│   fine-tuning-ready dataset                              │
│                                                          │
│   ┌────────────────────────────────────────────────┐     │
│   │ e.g. quantum error correction        │ 10 │    │     │
│   └────────────────────────────────────────────────┘     │
│   [ 🔥 Forge dataset ]                                   │
│                                                          │
│   ① Tavily pulls fresh sources                           │
│   ② Nemotron 3 Super generates Q&A pairs                  │
│   ③ Nemotron 3 Ultra grades & filters                     │
└──────────────────────────────────────────────────────────┘
```

### Screen 2 — Forging (live pipeline progress)

```
┌──────────────────────────────────────────────────────────┐
│  Forging dataset for "quantum error correction"…         │
│                                                          │
│   ✓ Fetching fresh sources via Tavily (5 found)          │
│   ⏳ Generating Q&A pairs — Nemotron 3 Super              │
│   · Grading pairs — Nemotron 3 Ultra                      │
│   · Filtering, deduping & exporting                       │
└──────────────────────────────────────────────────────────┘
```

### Screen 3 — Dataset (results)

```
┌──────────────────────────────────────────────────────────┐
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐          │
│  │   10    │ │    8    │ │    2    │ │    5    │          │
│  │Generated│ │  Kept   │ │Rejected │ │ Sources │          │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘          │
│                                 [ ⬇ Download JSONL ]    │
│  ┌────────────────────────────────────────────────┐     │
│  │ What is a logical qubit?                       │     │
│  │ A logical qubit is…                            │     │
│  │ accuracy 5/5  helpfulness 4/5  clarity 5/5      │     │
│  └────────────────────────────────────────────────┘     │
└──────────────────────────────────────────────────────────┘
```

### Screen 4 — Quality report

```
┌──────────────────────────────────────────────────────────┐
│  Quality report                                          │
│  ┌────────────────────────────────────────────────┐     │
│  │ ✗ Rejected — "Explain surface codes"           │     │
│  │   reason: answer drifts from source material   │     │
│  │   accuracy 2/5  helpfulness 3/5  clarity 4/5    │     │
│  └────────────────────────────────────────────────┘     │
│  Sources                                                 │
│   • https://…   • https://…                              │
└──────────────────────────────────────────────────────────┘
```

## Project structure

```
synthforge/
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI routes
│   │   ├── pipeline.py       # orchestration: sources → generate → grade → dedupe → export
│   │   ├── llm.py            # swappable OpenAI-compatible client (mock fallback)
│   │   ├── tavily_client.py  # topic → search → extract clean source texts
│   │   └── report.py         # quality report builder
│   ├── requirements.txt
│   └── .env.example
├── frontend/                 # Vite + React + Tailwind
│   └── src/
│       └── App.jsx           # input → progress → results + report + download
├── README.md
└── LICENSE
```

## NVIDIA + Nebius usage

- **NVIDIA Nemotron 3 Super** generates the Q&A pairs — fast and cost-efficient at scale.
- **NVIDIA Nemotron 3 Ultra** grades each pair on accuracy / helpfulness / clarity —
  the strongest judgment, used where it matters most.
- Both are called **at runtime through Nebius Token Factory's OpenAI-compatible
  API** — zero GPU infrastructure to manage. See `backend/app/llm.py`.
- **Tavily** (`tavily-python`) supplies the fresh sources every dataset is
  grounded in — see `backend/app/tavily_client.py`.

## License

MIT — see [LICENSE](LICENSE).
