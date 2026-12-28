# GPU Worker

Generic GitHub Actions workflow template for `self-hosted` GPU runners.

- Receives only an opaque `job_id` and a `data_ref` pointing to a private payload repository.
- Fetches the job payload in memory/workspace using `PRIVATE_REPO_PAT`.
- Purges temporary files after execution.
