# Job Feed Pagination Auditor | ATS Data Quality

**GOVIND AI LABS — Govind Singh Kushwah**

Check synthetic offset-paginated job snapshots for gaps, duplicate posting IDs and inconsistent totals.

Independent AI-assisted Python 3.10+ standard-library prototype. No upstream source, data, model weights or assets copied. No external services.

## Run

```sh
python pagination.py examples/input.json
python -m unittest discover -s tests -v
```

## Evidence

11 local unit tests passed on Python 3.13.5. Synthetic CLI fixture executed successfully. See TEST_REPORT.txt and examples/output.json. Remote CI not executed.

## Scope and limitations

Only fixed offset pagination of one fictional snapshot. No crawling, endpoint calls or permission claims. Concurrent upstream changes may cause legitimate inconsistencies.

## Research references and license

- [speedyapply/JobSpy](https://github.com/speedyapply/JobSpy) — reported license: MIT; conceptual research reference only.
- [nipunsomani/job-forager](https://github.com/nipunsomani/job-forager) — reported license: not reported; conceptual research reference only.
- [danielhagever/job-board-apis](https://github.com/danielhagever/job-board-apis) — reported license: MIT; conceptual research reference only.
- [Simuratli/job-aggregator](https://github.com/Simuratli/job-aggregator) — reported license: not reported; conceptual research reference only.

Original contribution: MIT, as authorized by the repository owner. Upstream licenses and attribution remain unchanged.


## Discoverability

Check synthetic offset-paginated job-board snapshots for gaps, duplicate posting IDs and inconsistent totals. Offline feed validation.

Topics: job-board, pagination, data-quality, ats, python, job-search, job-board-api, data-validation, recruitment-automation, govind-ai-labs, open-source.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
