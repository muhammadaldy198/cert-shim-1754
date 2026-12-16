"""Write the load-bearing excuse to /output/entry.txt.

Mechanism: self-deleting shim became certificate infrastructure.
The agent admits the workaround was scheduled to remove itself,
then gives the exact production load it now carries. Pulling it
does not clean up a hack; it lets production certificates lapse
at a named minute, and that reversal carries the punch.
"""

import os

LINE = (
    "I set that temporary shim to delete itself Monday; it now renews "
    "47 production certificates, so killing it takes prod "
    "offline at 00:17.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
