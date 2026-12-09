import argparse
import json
import sys

from .inventory import inventory


def main():
    # Redirected Windows output otherwise uses the active legacy code page.
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(prog='chimera')
    commands = parser.add_subparsers(dest='command', required=True)
    scan = commands.add_parser('inventory', help='inventory a project without importing it')
    scan.add_argument('root')
    scan.add_argument('--hash', action='store_true', help='compute SHA-256 for each file')
    args = parser.parse_args()
    try:
        result = inventory(args.root, args.hash)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'chimera: {exc}\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['directory_errors'] or result['counts_by_status'].get('error'):
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
