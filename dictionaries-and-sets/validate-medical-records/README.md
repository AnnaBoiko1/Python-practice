# Validate Medical Records

Python exercise: validate a list of medical records using dictionaries, sets, and regular expressions.

## Purpose

The script checks that each medical record:
- Has all required keys (`patient_id`, `age`, `gender`, `diagnosis`, `medications`, `last_visit_id`)
- Uses the correct data types and formats for each field
- Reports invalid records with clear error messages

## Main Functions

- `find_invalid_records(patient_id, age, gender, diagnosis, medications, last_visit_id)`
  - Builds a `constraints` dictionary with validation rules
  - Uses `re.fullmatch` for `patient_id` (`p\d+`) and `last_visit_id` (`v\d+`)
  - Returns a list of invalid field names

- `validate(data)`
  - Verifies that `data` is a list or tuple
  - Ensures each item is a dictionary with the exact required key set
  - Calls `find_invalid_records(**dictionary)` for each record
  - Prints specific messages for:
    - Wrong container type
    - Wrong element type
    - Missing/extra keys
    - Invalid field values
  - Returns `True` for valid data, `False` otherwise

## Skills Demonstrated

- Dictionary and set operations (`.keys()`, `set(...)`, comparison)
- Regular expressions with `re.fullmatch` and flags (`re.IGNORECASE`)
- Input validation and error reporting
- Use of `*args` / `**kwargs` patterns (`find_invalid_records(**dictionary)`)