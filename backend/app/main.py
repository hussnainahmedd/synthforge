"""SynthForge backend — FastAPI app. (To be implemented.)

Routes:
  POST /api/generate          -> { "job_id", "status" }
  GET  /api/jobs/{job_id}     -> status, pairs, quality report
  GET  /api/download/{job_id} -> JSONL file download
"""
