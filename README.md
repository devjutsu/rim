# Rim - The `node_modules` Cleaner

A simple and interactive utility to find and delete `node_modules` directories recursively.

## Description

This script searches for all directories named `node_modules` starting from a specified path (or the current directory). For each directory found, it displays its size and interactively prompts the user for action, making it a safe and convenient way to free up disk space.

## Requirements

- **Python 3**: The `rim.py` script requires Python 3.
- **rimraf**: The script uses the `rimraf` command for fast and reliable directory deletion. You must have it installed globally.
  ```sh
  npm install -g rimraf
  ```

## Usage

Run the script from your terminal, optionally providing a path to search in.

```sh
python3 rim.py [path]
```

- If `[path]` is provided, the script will search inside that directory.
- If no path is provided, it will search in the current directory.

### Example

```sh
# Search in the current directory
python3 rim.py

# Search in a specific project directory
python3 rim.py ~/projects/my-large-project
```

## Interactive Prompt

For each `node_modules` directory found, you will be prompted to take an action:

```
[1/5] /path/to/project/node_modules  (150.2MB)
  Delete? [y/n/a/s] (yes/no/all/skip all):
```

- **`y`** or **`yes`**: Delete this specific directory.
- **`n`** or **`no`** (or just pressing **Enter**): Skip this directory.
- **`a`** or **`all`**: Delete this directory AND all subsequent directories found without further prompts.
- **`s`** or **`skip`**: Skip this directory AND all subsequent directories.

Press `Ctrl+C` at any time to safely abort the entire operation.
