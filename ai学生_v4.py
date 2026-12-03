"""Backward-compatible entry point for users of the former v4 filename."""

import sys

from ai_student_v5 import main


if __name__ == "__main__":
    sys.exit(main())
