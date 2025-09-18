import os
import sys
import subprocess
import shutil
import math

def find_node_modules(search_path):
    """Recursively finds all 'node_modules' directories in a given path."""
    node_modules_dirs = []
    for root, dirs, files in os.walk(search_path):
        if 'node_modules' in dirs:
            full_path = os.path.join(root, 'node_modules')
            node_modules_dirs.append(full_path)
            # Prune the search into node_modules itself
            dirs.remove('node_modules')
    return node_modules_dirs

def get_dir_size(path):
    """Calculates the total size of a directory in human-readable format."""
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                if not os.path.islink(fp):
                    total_size += os.path.getsize(fp)
    except OSError:
        return "N/A"

    if total_size == 0:
        return "0B"
    size_name = ("B", "KB", "MB", "GB", "TB")
    i = int(math.floor(math.log(total_size, 1024)))
    p = math.pow(1024, i)
    s = round(total_size / p, 2)
    return f"{s}{size_name[i]}"

def delete_dir(path):
    """Deletes a directory using the rimraf command and prints status."""
    try:
        subprocess.run(['rimraf', path], check=True, capture_output=True)
        print("  -> Deleted.")
        return True
    except subprocess.CalledProcessError as e:
        print("  -> Error during deletion:")
        print(f"     {e.stderr.decode('utf-8', 'ignore').strip()}")
        return False

def main():
    """Main function to find and interactively delete node_modules."""
    # 1. Determine search directory
    search_dir = sys.argv[1] if len(sys.argv) > 1 else '.'
    abs_search_dir = os.path.abspath(search_dir)

    if not os.path.isdir(abs_search_dir):
        print(f"Error: Path not found or not a directory: {abs_search_dir}")
        sys.exit(1)

    # Check for rimraf once at the start
    if not shutil.which('rimraf'):
        print("Error: 'rimraf' command not found.")
        print("Please ensure it is installed globally (`npm install -g rimraf`) or is in your PATH.")
        sys.exit(1)

    # 2. Find directories
    print(f"Searching for node_modules in '{abs_search_dir}'...")
    dirs_to_delete = find_node_modules(abs_search_dir)

    if not dirs_to_delete:
        print("No node_modules directories found.")
        sys.exit(0)

    # 3. Loop, ask for confirmation, and delete
    dirs_count = len(dirs_to_delete)
    print(f"\nFound {dirs_count} director{'y' if dirs_count == 1 else 'ies'}.")
    
    delete_all = False
    skip_all = False

    for i, dir_path in enumerate(dirs_to_delete):
        if skip_all:
            break

        size = get_dir_size(dir_path)
        print(f"\n[{i+1}/{dirs_count}] {dir_path}  ({size})")

        if delete_all:
            print("  -> 'Delete all' is active. Deleting...")
            delete_dir(dir_path)
            continue

        # Ask for confirmation
        while True:
            try:
                reply = input("  Delete? [y/n/a/s] (yes/no/all/skip all): ").lower()
            except KeyboardInterrupt:
                print("\n\nOperation cancelled by user.")
                sys.exit(0)

            if reply in ('y', 'yes'):
                delete_dir(dir_path)
                break
            elif reply in ('n', 'no', ''):
                print("  -> Skipped.")
                break
            elif reply in ('a', 'all'):
                print("  -> Deleting and will delete all remaining.")
                delete_all = True
                delete_dir(dir_path)
                break
            elif reply in ('s', 'skip'):
                print("  -> Skipping and will skip all remaining.")
                skip_all = True
                break
            else:
                print("  Invalid input. Please use y, n, a, or s.")

    if skip_all:
        print("\nSkipped remaining directories.")

    print("\nDone.")

if __name__ == "__main__":
    main()