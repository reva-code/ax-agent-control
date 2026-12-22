"""The actual logic that ran inside the AX sandbox for the mechanics-only
demo. It opens app.py, finds the placeholder is_valid_ticket_id function,
and replaces it with a real implementation using a regex.

This is the extracted, readable version. It originally existed only as an
embedded string inside render_ax_task.py (the script that generated
ax-mechanics-demo.yaml), escaped into one line of that YAML's `command`
field so it could be transmitted as part of the Task spec.
"""
import re

path = "app.py"
src = open(path).read()

if "import re" not in src:
    src = src.replace("import json\n", "import json\nimport re\n", 1)

old_func = (
    "def is_valid_ticket_id(ticket_id):\n"
    "    \"\"\"Returns True if `ticket_id` looks like a valid ticket id.\n"
    "\n"
    "    TODO: implement validation — a valid id looks like \"TICKET-\" followed\n"
    "    by one or more uppercase letters/digits, e.g. \"TICKET-R1\", \"TICKET-42\".\n"
    "    \"\"\"\n"
    "    raise NotImplementedError"
)
new_func = (
    "def is_valid_ticket_id(ticket_id):\n"
    "    \"\"\"Returns True if `ticket_id` looks like a valid ticket id.\n"
    "\n"
    "    A valid id looks like \"TICKET-\" followed by one or more uppercase\n"
    "    letters/digits, e.g. \"TICKET-R1\", \"TICKET-42\".\n"
    "    \"\"\"\n"
    "    return bool(re.match(r\"^TICKET-[A-Z0-9]+$\", ticket_id))"
)
assert old_func in src, "function body not found - app.py may have changed"
src = src.replace(old_func, new_func, 1)
open(path, "w").write(src)
print("patched app.py")
