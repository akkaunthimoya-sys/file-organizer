# File Organizer

Sort files into folders named after their extensions. Uses Python 3 and the standard library.

```sh
python organize.py /path/to/folder          # preview only
python organize.py /path/to/folder --apply  # perform moves
```

The program skips hidden files, symbolic links and names already present at their destination. Back up important files before using `--apply`.
