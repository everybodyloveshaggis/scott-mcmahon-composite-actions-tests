# scott-mcmahon-composite-actions-tests

Test and demo workflows for the
[`dynatrace-action-*` composite actions](https://github.com/everybodyloveshaggis/scott-mcmahon-composite-actions).

| Workflow | Trigger | Needs Dynatrace? | What it proves |
| --- | --- | --- | --- |
| `01-dry-run-contract.yml` | push, PR, manual | No | Every action builds the exact expected payload (asserted with `jq`): event types, `dt.event.deployment.*` properties, YAML-hostile values, count `delta=` handling, JUnit parsing, SDLC attributes |
| `02-validation-negative.yml` | push, PR, manual | No | 8 invalid inputs all fail before sending. A rejected send doesn't break the build when `fail-on-error: false` |
| `03-demo-pipeline.yml` | push to main, manual | Optional | Realistic build → test → deploy → report pipeline using all 7 actions. Runs in dry-run until `DT_URL` is set |
| `04-live-smoke.yml` | manual | **Yes** | Sends one item per action to a real tenant with `fail-on-error: true` |

> The workflows reference the actions at `@main` until a `v1` release tag
> exists in the actions repo. Then switch them to `@v1` (or a commit SHA).

The sample app (`app/pricing.py` + `tests/`) gives the pipeline real pytest
JUnit output: 5 test cases, 4 passed, 1 skipped.

## Running against a real tenant

1. Create a Dynatrace access token with `events.ingest`, `metrics.ingest` and
   `openpipeline.events_sdlc` (Platform token: `storage:events:write`,
   `storage:metrics:write`, `openpipeline.events_sdlc`).
2. In **Settings → Environments**, create `dynatrace-smoke` (and `staging` /
   `production` for the demo pipeline). On each one, add:
   - variable `DT_URL` = `https://<env-id>.live.dynatrace.com`
   - secret `DT_TOKEN`
3. Run **04 - Live smoke test** manually, then open the job summary for the DQL to
   verify the data arrived.

Once `DT_URL` is set, `03-demo-pipeline.yml` switches from dry-run to live
automatically.

## Verify in Dynatrace (DQL)

```
fetch events, from: now()-1h
| filter github.repository == "everybodyloveshaggis/scott-mcmahon-composite-actions-tests"
| fields timestamp, event.type, title, dt.event.deployment.release_stage, github.run_url
```

```
timeseries avg(github.tests.pass_rate), by: { test.suite }, from: now()-7d
```

```
fetch events, from: now()-1h
| filter event.kind == "SDLC_EVENT" and event.provider == "github.actions"
```
