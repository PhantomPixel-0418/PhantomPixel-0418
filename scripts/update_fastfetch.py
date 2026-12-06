#!/usr/bin/env python3
"""Update the Fastfetch section of the profile README."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from readme_utils import PROMPT, update_section


def main():
    executable = sys.argv[1] if len(sys.argv) > 1 else "fastfetch"
    config = {
        "logo": {"type": "builtin", "source": "ubuntu_small"},
        "modules": [
            {"type": "title", "format": PROMPT.removesuffix(":~$")},
            "separator",
            "os",
            "kernel",
            "cpu",
            {"type": "memory", "format": "{total}"},
        ],
    }

    try:
        with TemporaryDirectory() as directory:
            config_path = Path(directory) / "readme.jsonc"
            config_path.write_text(json.dumps(config), encoding="utf-8")
            result = subprocess.run(
                [executable, "--pipe", "--config", str(config_path)],
                capture_output=True,
                encoding="utf-8",
                check=True,
                timeout=15,
            )
    except (OSError, subprocess.SubprocessError, UnicodeError) as error:
        print(f"Fastfetch failed, keeping the previous README section: {error}")
        return

    # 保留字符画的前导空格，只去掉行尾空白。
    output = "\n".join(line.rstrip() for line in result.stdout.splitlines()).rstrip()
    if not output or "\x1b" in output:
        print("Fastfetch did not produce plain text, keeping the previous README section")
        return

    update_section("fastfetch", f"{PROMPT} fastfetch\n\n{output}")


if __name__ == "__main__":
    main()
