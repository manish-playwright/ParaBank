# ParaBank UI automation

The scheduled Jenkins pipeline creates a unique ParaBank test user before the
login tests run. It stores that build's generated credentials in the ignored
`.parabank_credentials.json` file and deletes the file after the build.

## Run locally

From the repository root, register a fresh user and then run the tests:

```powershell
python scripts\register_user.py
python -m pytest -q
```

Pytest generates a self-contained `report.html` after each test run, with an
entry for every test result. Jenkins also archives the report for each build.
Registration creates a test profile with synthetic data. Do not commit the
generated credentials file.

## Jenkins

Convert the current Freestyle job to a Pipeline job, or create a Pipeline job
configured to load this repository's `Jenkinsfile`. A Freestyle job will not
use the Jenkinsfile. The pipeline is scheduled for 9:00 AM India Standard Time
and checks out cleanly before registering the user and running pytest.

The reported `ConfigInvalidException` is caused by a malformed Git config in
the existing Jenkins workspace, not by this repository's tracked Git config.
Before the first pipeline run, use Jenkins' **Wipe Out Current Workspace** for
the `ParaBank` job (or remove that job's workspace) so Jenkins can recover from
the corrupted `.git` directory. The pipeline cleans the workspace before each
subsequent checkout.