## Installation
```
curl --silent -O -L https://keploy.io/install.sh && source install.sh
```

## Prerequisite

```
export API_KEY=your-api-key
```
- `python -m venv venv`
- `source venv/bin/activate`
- `pip install -r requirements.txt`

## How to run
- `./command.sh` or `./command-with-coverage.sh`

## Problems
- Need to have at least one test.
    - Try to remove `TestAdd` class in `test_math.py`, and run `command.sh`, expected to fail.
- If a generated test fails when running the command, the file will be rolled back.
- Python-generated tests often have incorrect indentation, which results in test errors.