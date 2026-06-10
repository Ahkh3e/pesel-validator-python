# PESEL validator and decoder

Validate a PESEL and read the date of birth and sex it contains.

## The problem

A PESEL packs a date of birth, a serial number, the sex and a check digit into eleven digits. The month field carries the century in an offset, which is the part people get wrong. Decoding it lets you cross-check the number against the date of birth on a form or an ID card.

## Usage

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd pesel-validator-python
python -m unittest discover -s tests
```

## Example

```python
from pesel import validate_pesel

result = validate_pesel('44051401359')
print(result)
```

Result:

```json
{
  "valid": true,
  "reason": null,
  "birth_date": "1944-05-14",
  "sex": "M"
}
```

Or from the command line:

```bash
python -m pesel '44051401359'
```

## Details

- Requires exactly 11 digits.
- Computes the check digit with the weights 1-3-7-9 repeated, as (10 - sum mod 10) mod 10.
- Reads the century from the month offset: 1-12 is 1900s, 21-32 is 2000s, 41-52 is 2100s, 61-72 is 2200s and 81-92 is 1800s.
- The tenth digit gives the sex: odd for men, even for women.

## API

- `validate_pesel(value)`

## Known limits

- Only the structure is checked. The calendar date is validated, but not whether the number was issued.
- A PESEL is a personal identifier: keep it out of logs.

## Checking it works

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## Going further

To connect a PESEL to a real person during onboarding, FaceOnLive's ID document recognition and liveness detection SDKs handle the document and the selfie.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
