# splunk-homelab-alerts

A Splunk app providing the `zammad` custom alert action, plus the delivery
defaults every homelab detector inherits.

## Why a `[default]` stanza and not a stanza-name prefix

In `savedsearches.conf` only `[default]` is inherited, and only inside its app: a
stanza name prefix such as `HomelabAlert -` groups alerts and names their tickets.

## Installation

Each GitHub release carries the packaged app. The deployment pins one version
and unpacks it over the installed one, which keeps `local/`.

The `svc-splunk` Zammad token is provisioned separately by
`ansible-proxmox-apps` (`roles/zammad`) and delivered to Splunk's
`storage/passwords` at converge. The action stays inert until it arrives.

## Usage

Saved searches in this app inherit both delivery and scheduling from the
`[default]` stanza in `default/savedsearches.conf`. A new detector needs only
its own search and cron:

```ini
[HomelabAlert - indexer queue blocked]
search = <the detector search>
cron_schedule = */5 * * * *
disabled = 0
```

## Backup and data-protection alerts

- `HomelabAlert - backup unit failed`: checks daily and weekly systemd backup
  units every 15 minutes.
- `HomelabAlert - nightly backup silent`: checks daily backup success within 26
  hours at 10:15 UTC.
- `HomelabAlert - weekly backup silent`: checks weekly backup success within 8
  days at 10:20 UTC.
- `HomelabAlert - backup vzdump task failed`: reports Proxmox VE (PVE) task
  errors every 15 minutes.
- `HomelabAlert - backup job did not start`: reports a scheduled backup job that
  stays away longer than its own longest pause.
- `HomelabAlert - guest without a backup`: sends one message for each guest whose
  last backup passed the age limit, and names another copy if there is one.
- `HomelabAlert - guests without a backup, weekly list`: lists on Monday every
  guest that is still without a backup.
- `HomelabAlert - replication job fails`: lists for each node the replication
  jobs that failed three times in a row.
- `HomelabAlert - copy job silent`: lists for each node the declared copy jobs
  that sent no report for 26 hours.
- `HomelabAlert - backup vzdump task stuck`: reports tasks without an end line
  after 4 hours at 10:30 UTC.
- `HomelabAlert - backup vzdump guest stalled`: reports a guest whose vzdump
  backup started more than 45 minutes ago with no finish or failure line from
  the same host. Checks every 15 minutes.
- Proxmox Backup Server (PBS) status (`HomelabAlert - backup PBS status
  failed`): reports failures, snapshots or daily prunes older than 26 hours, and
  weekly verification or garbage collection older than 8 days. Checks every 15
  minutes.
- `HomelabAlert - backup PBS task failed`: reports PBS task errors every 15
  minutes, one result per host and error.

The vzdump expected-node macro is empty until nodes are configured, so the
missed-run alert returns no rows by default. The PBS alerts require `pbs-status`
and `pbs-task` events in the shared OS log indexes. Splunk cron uses the search
head's configured time zone, which must be UTC. See [Splunk's alert scheduling
docs](https://help.splunk.com/en/splunk-enterprise/alert-and-respond/alerting-manual/10.2/create-alerts/use-cron-expressions-for-alert-scheduling).

Everything else — the Zammad action, group, priority, correlation key,
`allow_skew` — comes from `[default]`. Override any of them by setting the same
key in the stanza; the stanza wins.

## Job run times

- `HomelabAlert - job runs too long`: one critical alert per job name and day
  when a Semaphore, Terrakube, Hatchet or Hermes job runs longer than 30
  minutes, or longer than three times its median of 14 days plus 20 minutes. It
  also covers jobs that still run. Checks every 5 minutes.
- `HomelabAlert - job cut by its limit`: one alert per job and day when a time
  limit ended a GitHub, Semaphore or Terrakube job. Checks every 15 minutes.
- `HomelabAlert - Semaphore job keeps failing`: hourly, one ticket per job whose
  last three runs failed. The row's `ticket_for` joins the title.
- `HomelabAlert - jobs close to their limit`: one post a day that names every
  GitHub and Semaphore job whose slowest good run of the day used more than 80
  percent of its time limit.
- `lookups/homelab_job_time_limits.csv`: the jobs with a higher limit of their
  own. Each line names the task that tracks making the job faster.

## Silence alerts

- `HomelabAlert - firewall log silent`: reports an active Proxmox node with no
  firewall policy log in the last hour. Checks every 15 minutes.
- `index_gap_detector`: one message when an index receives nothing for longer
  than its limit in `lookups/homelab_index_limits.csv`, or for a day when it has
  no row there. A row with an `exempt_reason` is left out.
- `feed_gap_detector`: one message an hour at most when steady feeds (index and
  sourcetype) receive nothing for six hours, while the rest of their index still
  reports.
- `os_silence_detector` and `hardware_silence_detector`: one message when a
  system stays silent for longer than three times its usual pause.
- `silent_sources_weekly`: every Monday, all indexes and systems that sent
  nothing for a day, and what is left out on purpose. The systems come from
  `pve_os_emitters.csv`, which the deployment writes into `lookups/`.

## Mac alerts

- `HomelabAlert - launchd job keeps failing`: reports a launchd job that ended
  with an error on each of its last three runs, with severity 3. Checks hourly
  and opens one ticket per host and job. A job is only judged once three runs
  fall inside the 73-hour window; jobs that Apple ships and single SSH sessions
  are left out.
- `HomelabAlert - Mac cluster link lost`: reports that the model server that
  runs across two Macs lost the connection between them, with severity 4. The
  server recovers by itself, so the alert is reported as over after 24 hours
  without another loss.
- `HomelabAlert - Mac cluster link lost repeatedly`: the same loss at least 3
  times in 24 hours, with severity 5.

## Storage alerts

- `HomelabAlert - ZFS pool fill warning`: reports the latest pool capacity in
  the 70-80% band, with severity 3.
- `HomelabAlert - ZFS pool days to full`: fits a linear trend to seven days of
  free space and reports a projected fill under 30 days; flat or growing free
  space is skipped.

## Web proxy alerts

- `HomelabAlert - web proxy refused an address`: reports each target that was
  asked for by address and refused, with severity 3. Names that were refused
  are left out.

## Local agent alerts

- `HomelabAlert - local agent privacy violation`: reports privacy violation
  events, with severity 4.
- `HomelabAlert - local agent canary failed`: reports canary errors.
- `HomelabAlert - local agent silent`: reports more than 26 hours without an
  event.
- `HomelabAlert - agent delegation route failing`: reports, hourly, a delegated
  task that stopped with no executor, or an executor that failed more than half
  of at least four attempts.

Detectors live in `ansible-splunk`'s `homelab_alerts` app today. They migrate
here one at a time. The app default disables searches; a detector stanza
overrides it when the detector is intentionally enabled.

The `llm_token_usage_by_tier` saved search is an informational report. It groups
daily input, output, and cached-input token totals by registry tier, billing
class, model, and provider. It overrides the app defaults with scheduling and
the Zammad action disabled, so it can be opened manually without dispatching an
alert.

## Hermes reports

- `hermes_cron_delivered_run_rate`: hourly per-job delivered-run rate for the
  Hermes cron agents — runs started, completed, failed, delivered, delivery
  failed and suppressed over 24 hours, with a TOTAL row.

## Recovered alerts

- `homelab_alert_recovered` and `homelab_alert_recovered_critical`: every 10
  minutes, name every alert of the `keystone` and `critical` hub topics that
  has been healthy for three checks in a row — one row per time it was over its
  line.
- `homelab_alert_recovered_jobs`: hourly, closes the ticket of a Semaphore job
  that ran well again.
- A check counts as healthy only when the search ran, read events, and
  returned none of them, and the last hit has to be at least an hour old.
- A search that matches only the fault itself reads no events when all is well.
  Its alert is named after 24 hours without a hit, if no run failed in that
  time. Its `proof` field then says "no hit for 24 hours", which does not prove
  a repair.
- Never named after a quiet day: alerts whose finding is missing data, and
  events a person has to look at (privileged use, intrusion attempts, kernel
  panics).
- All three are reports: the Zammad action is off, the deployment sends their
  message with a "resolved" mark.

## Agent evaluation reports

- `agent_evals_daily_report`: one message a day with what did not run, then each
  suite and model against its last eight days. `ansible-splunk` turns the
  delivery on in `local/`.
- Two alerts read the same rows: no result last night, and a result below the
  range of those days, whose ticket a person closes. A new suite or model joins
  with its first event. All run Monday to Saturday, like the nightly job.

## The `zammad` alert action

`bin/zammad.py` opens a Zammad incident, or appends an article to the open one
carrying the same correlation key. Splunk invokes it with `--execute` and one
JSON payload on stdin; a non-zero exit marks the action failed.

**Dedup is by ticket title.** The correlation key defaults to `$name$`, the
saved-search name — already unique, already stable across firings, and already
the title, so there is no second identifier to drift. A detector on a `*/5`
cron appends to one open ticket instead of opening one per cycle. Only `new`
and `open` tickets match, so a recurrence after closure opens a fresh incident.

Tags are deliberately not used: the tag field is not reliably queryable on this
instance (a `tags:*` query matched a ticket whose tags were `null`), whereas
title and state field queries are.

### Credentials

The action authenticates as **`svc-splunk`**, its own Zammad service account,
so incidents opened by a deterministic saved search are attributable to Splunk
rather than to Hermes. The token reaches `storage/passwords` under realm
`zammad`, username `svc-splunk`. It is never written into `savedsearches.conf`.

Authorization rides the **token's** `preferences` scopes, not the user's roles:
a token whose preferences omit a scope is rejected however privileged its user
is. The `svc-splunk` token carries `ticket.agent` only.

### Why a Python handler in a repo that avoids scripts

A modular alert action is Splunk's only extension point for outbound
integrations — scripted alerts are deprecated in favour of exactly this. There
is no native Zammad action, so the app *is* the native path rather than glue
routing around one. The handler is kept to the contract: read payload, resolve
credential, search, create-or-append.

## API

The handler speaks three Zammad REST calls, all under `/api/v1`:

| Call | Purpose |
| --- | --- |
| `GET /tickets/search?query=...` | find the open ticket |
| `POST /tickets` | open a new incident when none matches |
| `PUT /tickets/{id}` | append an article to the matching open incident |

Authentication is an `Authorization: Token token=<value>` header — a Zammad API
token, not a username/password pair.

## Layout

```text
default/app.conf                     app registration
default/alert_actions.conf           [zammad] action contract
default/savedsearches.conf           [default] delivery block
default/data/ui/alerts/zammad.html   alert-action setup UI
default/macros.conf                  shared search macros
bin/zammad.py                        the handler (stdlib only)
metadata/default.meta                exports the action to system scope
```

`metadata/default.meta` must keep `export = system`: searches of other apps use
the action and the macro `homelab_os_log_indexes`, and without the export they
resolve to nothing.

## Tests

```sh
python3 bin/zammad.py --selftest
python3 -m unittest discover -s tests -p 'test_*.py'
```

Covers the alert-action contract and the shared OS log index macro. No network.

## License

Same terms as the rest of the homelab infrastructure repositories.
