# Regex Tester

Test and debug regular expressions with a CLI tool.

## Features

- Pattern matching with highlights
- Group extraction
- Find and replace
- Pattern explanation
- JSON output for automation

## Usage

### Test pattern
```bash
python regex_tester.py '\d+' "abc123def456"
# Output: 123\n456
```

### Find groups
```bash
python regex_tester.py '(\w+)@(\w+)\.(\w+)' "email@test.com" -g
# Output: {"match": "email@test.com", "group_1": "email", "group_2": "test", "group_3": "com"}
```

### Replace
```bash
python regex_tester.py '\d+' "abc123" -r "X"
# Output: abcX
```

### Flags
```bash
python regex_tester.py 'test' "TEST" -i  # Case insensitive
python regex_tester.py '^start' "line1\nstart" -m  # Multiline
```

## Use Cases

- Debug regex patterns
- Extract data from text
- Validate input formats
- Parse log files

## Tip

For complex patterns, use regex101.com for visual explanation.

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
