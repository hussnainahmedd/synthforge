// SynthForge frontend. (To be implemented by Mahnoor.)
//
// Views: topic input -> live pipeline progress -> results + quality report + JSONL download.
//
// API contract:
//   POST /api/generate       { topic, num_pairs } -> { job_id, status }
//   GET  /api/jobs/{job_id}  -> { job_id, status, pairs, report }
//   GET  /api/download/{id}  -> JSONL file

export default function App() {
  return null
}
