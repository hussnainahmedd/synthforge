"""Pipeline orchestration. (To be implemented.)

run_pipeline(job_id, topic, num_pairs):
  sources -> generate -> grade -> filter (GRADE_KEEP_THRESHOLD) ->
  dedupe -> JSONL export. Results land in JOB_STORE.
"""
