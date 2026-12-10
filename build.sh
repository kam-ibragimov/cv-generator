#!/bin/sh
# Builds every CV from my_cv/*.yaml into my_cv/output/<file name>/ (PDF and Markdown).
# The first run creates .venv and installs the packages from requirements.txt.
cd "$(dirname "$0")" || exit 1
export PYTHONUTF8=1
export PYTHONPATH=src

venv=.venv
bin=bin
if [ "$(uname -s)" != "Linux" ] && [ -d .venv/Scripts ]; then
    # Git Bash on Windows:
    bin=Scripts
elif [ -d .venv/Scripts ]; then
    # In WSL, the project folder may already hold a Windows environment. Keep it intact:
    venv=.venv-linux
fi

if [ ! -x "$venv/$bin/python" ]; then
    python=
    for candidate in python3 python; do
        if "$candidate" -c "import sys; sys.exit(sys.version_info < (3, 12))" 2>/dev/null; then
            python=$candidate
            break
        fi
    done
    if [ -z "$python" ]; then
        echo "Python 3.12 or newer is not installed."
        exit 1
    fi
    echo "Creating the virtual environment..."
    if ! "$python" -m venv "$venv"; then
        # Without this, the next run would take the incomplete environment for a ready one:
        rm -rf "$venv"
        echo "Could not create the virtual environment."
        echo "On Debian and Ubuntu, install it first: sudo apt install python3-venv"
        exit 1
    fi
    [ -d "$venv/Scripts" ] && bin=Scripts
fi

# Install only on the first run or after requirements.txt has changed:
installed="$venv/installed-requirements.txt"
if ! cmp -s requirements.txt "$installed"; then
    echo "Installing packages. This may take a minute..."
    if ! "$venv/$bin/python" -m pip install --quiet --disable-pip-version-check -r requirements.txt; then
        echo "Could not install the packages. See the errors above."
        exit 1
    fi
    cp requirements.txt "$installed"
fi

found=0
failed=0
for file in my_cv/*.yaml my_cv/*.yml; do
    [ -f "$file" ] || continue
    found=1
    name=$(basename "$file")
    printf '\n=== %s\n' "$name"
    "$venv/$bin/python" -m rendercv render "$file" \
        --output-folder "$PWD/my_cv/output/${name%.*}" \
        --dont-generate-png --dont-generate-html || failed=1
done

if [ "$found" -eq 0 ]; then
    echo "No YAML files in the my_cv folder. Copy one from the examples folder and edit it."
    exit 1
fi

echo
if [ "$failed" -ne 0 ]; then
    echo "Some CVs were not built. See the errors above."
    exit 1
fi
echo "Done. The results are in my_cv/output"
