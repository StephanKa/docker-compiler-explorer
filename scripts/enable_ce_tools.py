import sys
from pathlib import Path


def main():
    if len(sys.argv) < 3:
        usage = (
            'Usage: enable_ce_tools.py <config-directory> <tool-id> '
            '[<tool-id> ...]'
        )
        raise SystemExit(usage)

    config_directory = Path(sys.argv[1])
    tool_ids = sys.argv[2:]
    properties_files = list(config_directory.glob('c++.*.properties'))
    found_tools_property = False

    for properties_file in properties_files:
        lines = properties_file.read_text(encoding='utf-8').splitlines()
        changed = False
        for index, line in enumerate(lines):
            if not line.startswith('tools='):
                continue
            found_tools_property = True
            configured_tools = [
                tool for tool in line.partition('=')[2].split(':') if tool
            ]
            for tool_id in tool_ids:
                if tool_id not in configured_tools:
                    configured_tools.append(tool_id)
                    changed = True
            lines[index] = f'tools={":".join(configured_tools)}'

        if changed:
            contents = '\n'.join(lines) + '\n'
            properties_file.write_text(contents, encoding='utf-8')

    if not found_tools_property:
        message = (
            'No C++ properties file with a tools list found in '
            f'{config_directory}'
        )
        raise RuntimeError(message)


if __name__ == '__main__':
    main()
