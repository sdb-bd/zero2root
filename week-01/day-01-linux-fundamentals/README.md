# Day 1 — Linux Fundamentals

## Learning objectives

- Navigate the Linux filesystem and recognize common top-level directories.
- Create, inspect, copy, move, and remove files safely.
- Explain ownership and read/write/execute permissions.
- Understand the relationship between users, groups, and access control.

## Concepts

### Filesystem hierarchy

Linux presents files and devices beneath one root directory, `/`. Common locations include:

| Path | Typical purpose |
| --- | --- |
| `/` | Filesystem root |
| `/home` | Regular users' home directories |
| `/root` | Root user's home directory |
| `/etc` | System-wide configuration |
| `/var` | Variable data such as logs and queues |
| `/tmp` | Temporary files; cleanup policy varies |
| `/usr` | Most userland applications and shared data |
| `/bin`, `/sbin` | Essential commands; may be merged into `/usr` |
| `/dev` | Device interfaces |
| `/proc`, `/sys` | Kernel and process information interfaces |

The exact layout and symlinks can differ between distributions.

### Users, groups, ownership, and permissions

Every process runs with an identity, usually a user and one or more groups. Files have an owning user and group. The familiar permission triplets apply to **user**, **group**, and **others**: `r` reads, `w` writes, and `x` executes a file or permits traversal of a directory. Numeric modes use `r=4`, `w=2`, and `x=1`; for example, `640` means owner read/write, group read, and no permissions for others.

Least privilege means granting only the access needed. Changing ownership or permissions can expose data or break services; inspect first and avoid broad recursive changes.

## Commands

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `pwd` | Prints the current working directory. | Before using relative paths. | One path, such as `/home/student`. |
| `ls -la` | Lists entries, including hidden files, with metadata. | Inspecting a directory. | Names, permissions, ownership, and timestamps; exact columns vary. |
| `cd /path` | Changes the shell's working directory. | Navigating. | Usually no output; invalid paths produce an error. |
| `mkdir -p ~/practice/week1` | Creates the directory and missing parents. | Preparing a workspace. | No output on success; existing directories are accepted with `-p`. |
| `touch notes.txt` | Creates an empty file or updates timestamps. | Creating a harmless scratch file. | No output on success. |
| `cp notes.txt notes-copy.txt` | Copies a file. | Duplicating a file before editing. | Creates the destination; overwriting behavior depends on options and aliases. |
| `mv notes-copy.txt archive.txt` | Moves or renames a path. | Organizing files. | Usually no output; destination may be overwritten, so check first. |
| `rm -- notes-copy.txt` | Removes a file. | Deleting a known, disposable file. | Usually no output; removal is generally not recoverable through the command. |
| `cat notes.txt` | Writes the entire file to standard output. | Reading a short text file. | File contents; large files can overwhelm a terminal. |
| `less notes.txt` | Opens an interactive pager. | Reading longer files. | Scrollable view; press `q` to exit. |
| `head -n 10 notes.txt` | Displays the first ten lines. | Previewing the start of a file. | Up to ten lines. |
| `tail -n 10 notes.txt` | Displays the last ten lines. | Checking recent log lines. | Up to ten lines; `tail -f` follows new lines until interrupted. |
| `chmod 640 notes.txt` | Changes permission bits. | Applying a deliberate access policy. | Usually no output; verify with `ls -l`. |
| `chown user:group notes.txt` | Changes owner and group. | Correcting ownership when authorized. | Usually no output; changing ownership may require elevated privileges. |
| `id` | Shows the current user's UID, primary group, and supplementary groups. | Checking the identity used by the current shell. | Identity and group IDs/names. |
| `groups` | Lists group memberships for the current or specified user. | Checking group-based access context. | One or more group names. |
| `printf '%s\n' 'text'` | Formats and writes text to standard output. | Creating predictable text in a shell exercise. | The text followed by a newline; shell redirection can send it to a file. |

## Practical exercises

Use a disposable directory under your home directory:

```sh
mkdir -p ~/practice/week1
cd ~/practice/week1
pwd
touch notes.txt
printf '%s\n' 'Linux practice file' > notes.txt
cp notes.txt notes-copy.txt
mv notes-copy.txt archive.txt
ls -la
chmod 640 notes.txt
ls -l notes.txt
head -n 1 notes.txt
rm -- archive.txt
```

The `>` redirection operator sends standard output to a file and replaces that file's prior contents if it exists. In this exercise that is safe because `notes.txt` was just created inside the disposable directory.

**What:** Create and inspect a scratch file and a copy. **Why:** Practice basic file operations without touching system files. **When:** In a personal practice directory. **Expected behavior:** `pwd` shows the practice path; listing shows the files; the permission display reflects owner read/write and group read; the copy is removed at the end. Do not run these commands against files you have not verified.

Inspect identity and groups with `id` and `groups`. Do not change ownership on system files as an exercise.

## Key takeaways

- Absolute paths start at `/`; relative paths start at the current directory.
- Directory execute permission controls traversal, not execution of a program.
- `rm` and permission changes can have lasting effects; verify paths and scope first.
- The effective access decision also depends on ACLs, mount options, capabilities, and security modules—not only the basic mode bits.

## Common mistakes

- Assuming `rm` moves a file to a recoverable trash.
- Using `chmod 777` as a generic fix instead of diagnosing the required access.
- Confusing a directory's read permission (listing names) with execute permission (traversal).
- Using relative paths without checking `pwd`.

## Knowledge check

1. What is the difference between `/etc` and `/home`?
2. What permissions does `750` grant to owner, group, and others?
3. Why should you inspect a path before running `rm` or `chown`?
