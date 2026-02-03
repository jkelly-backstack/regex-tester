#!/usr/bin/env python3
"""
Regex Tester - Test and debug regular expressions.
"""

import re
import argparse
import json
from typing import List, Match, Optional


def test_pattern(pattern: str, text: str, flags: int = 0) -> List[dict]:
    """Test a regex pattern against text."""
    try:
        regex = re.compile(pattern, flags)
        matches = list(regex.finditer(text))
        return [{
            'match': m.group(),
            'start': m.start(),
            'end': m.end(),
            'span': (m.start(), m.end()),
            'groups': m.groups() if m.groups() else None
        } for m in matches]
    except re.error as e:
        return [{'error': str(e)}]


def find_all_groups(pattern: str, text: str, flags: int = 0) -> List[dict]:
    """Find all capturing groups."""
    try:
        regex = re.compile(pattern, flags)
        matches = []
        for m in regex.finditer(text):
            groups = {'match': m.group()}
            for i, g in enumerate(m.groups(), 1):
                groups[f'group_{i}'] = g
            matches.append(groups)
        return matches
    except re.error as e:
        return [{'error': str(e)}]


def replace_pattern(pattern: str, text: str, replacement: str, 
                    count: int = 0, flags: int = 0) -> dict:
    """Replace pattern matches."""
    try:
        regex = re.compile(pattern, flags)
        if count > 0:
            result = regex.sub(replacement, text, count=count)
        else:
            result = regex.sub(replacement, text)
        return {
            'original': text,
            'replaced': result,
            'replacements': text.count(replacement) if replacement else 0
        }
    except re.error as e:
        return {'error': str(e)}


def explain_pattern(pattern: str) -> dict:
    """Explain regex pattern components."""
    explanation = []
    pattern = pattern.strip()
    
    # Common patterns
    patterns = [
        (r'\d+', 'Digits'),
        (r'\w+', 'Word characters'),
        (r'\s+', 'Whitespace'),
        (r'.', 'Any character'),
        (r'^', 'Start of string'),
        (r'$', 'End of string'),
        (r'\b', 'Word boundary'),
        (r'*', '0 or more'),
        (r'+', '1 or more'),
        (r'?', '0 or 1'),
        (r'{n}', 'Exactly n'),
        (r'{n,m}', 'Between n and m'),
        (r'[abc]', 'Any of a, b, or c'),
        (r'[^abc]', 'Not a, b, or c'),
        (r'(abc)', 'Capturing group'),
        (r'(?:abc)', 'Non-capturing group'),
        (r'|', 'Alternation'),
        (r'\\d', 'Digit'),
        (r'\\w', 'Word character'),
        (r'\\s', 'Whitespace'),
    ]
    
    return {'pattern': pattern, 'explanation': 'Use regex101.com for detailed analysis'}


def main():
    parser = argparse.ArgumentParser(
        description="Test and debug regular expressions"
    )
    parser.add_argument('pattern', nargs='?', help='Regex pattern')
    parser.add_argument('text', nargs='?', help='Text to match')
    parser.add_argument('-r', '--replace', help='Replacement string')
    parser.add_argument('-c', '--count', type=int, default=0, help='Max replacements')
    parser.add_argument('-i', '--ignore-case', action='store_true', help='Case insensitive')
    parser.add_argument('-m', '--multiline', action='store_true', help='Multiline mode')
    parser.add_argument('-g', '--groups', action='store_true', help='Show groups only')
    parser.add_argument('-e', '--explain', action='store_true', help='Explain pattern')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    flags = 0
    if args.ignore_case:
        flags |= re.IGNORECASE
    if args.multiline:
        flags |= re.MULTILINE
    
    if args.explain and args.pattern:
        result = explain_pattern(args.pattern)
        print(json.dumps(result) if args.json else result['explanation'])
        return
    
    if args.pattern and args.text:
        if args.replace:
            result = replace_pattern(args.pattern, args.text, args.replace, args.count, flags)
            print(json.dumps(result) if args.json else result.get('replaced', result.get('error')))
        elif args.groups:
            result = find_all_groups(args.pattern, args.text, flags)
            print(json.dumps(result, indent=2) if args.json else result)
        else:
            result = test_pattern(args.pattern, args.text, flags)
            print(json.dumps(result, indent=2) if args.json else 
                  '\n'.join(m['match'] for m in result if 'match' in m))
        return
    
    parser.print_help()


if __name__ == "__main__":
    main()
