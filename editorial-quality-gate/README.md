# Editorial delivery quality gate

A small, independent Python demonstration of deterministic quality checks for a fictional editorial batch. It validates the presence of required output formats, duplicate records, valid format names and human review flags.

## Run locally

```sh
python editorial_check.py
python -m unittest -v
```

The example intentionally returns a review-required error. Six unit tests cover valid delivery, missing formats, missing review, duplicates, invalid fields and empty input or requirements.

The manifest is a toy example, not a production contract. This sample assumes a list of dictionaries and does not validate actual image files, dimensions, approval identities or publication permissions. No external libraries, client data, AI credentials, network access or production integrations are required. The code was written independently for this portfolio.
