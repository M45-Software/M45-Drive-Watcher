"""Allow Ubuntu 24.04 Qt dependencies to resolve on Ubuntu 26.04 too."""
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


def add_alternatives(control):
    pattern = r'(libqt6(?:dbus|gui|widgets)6)t64( \(>= [^)]+\))'
    return ''.join(
        re.sub(pattern, r'\g<0> | \1\2', line) if line.startswith('Depends:') else line
        for line in control.splitlines(keepends=True)
    )


def update(package):
    with TemporaryDirectory(dir=package.parent) as directory:
        root = Path(directory) / 'unpacked'
        subprocess.run(['dpkg-deb', '--raw-extract', package, root], check=True)
        control = root / 'DEBIAN/control'
        original = control.read_text()
        updated = add_alternatives(original)
        if original != updated:
            control.write_text(updated)
            output = Path(directory) / package.name
            subprocess.run(['dpkg-deb', '--root-owner-group', '--build', root, output], check=True)
            output.replace(package)


if __name__ == '__main__':
    update(Path(sys.argv[1]))
