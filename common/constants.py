"""
Constants used in tests
"""

from typing import Final, List, LiteralString

# Successful completion of any request via JSON RPC
REQ_SUCCESS_CODE: Final[int] = 200
# Stop script execution for the specified number of seconds
PAUSE: Final[int] = 3
# class Deviation()
TIME_SPENT_SSH_CONN: Final[int] = 5
TIME_SPENT_LOGGING: Final[int] = 3
TIME_SPENT_EXEC_PDU_CMD: Final[int] = 2

# --- using only PoE test
# Maximum power value(W)
POWER_LIMIT: Final[int] = 120
# Minimum allowable port voltage value
MINIMAL_POWER: Final[float] = 2.0
# Pause between data outputs after one successful test iteration
PAUSE_BETWEEN_OUT: Final[int] = 1
# ---
PASSED: Final[LiteralString] = 'PASSED'
FAILED: Final[LiteralString] = 'FAILED'

# class MsgType()
INFO: Final[LiteralString] = 'INFO'
EXCEPTION: Final[LiteralString] = 'EXCEPTION'
# stamps
BEGIN: Final[LiteralString] = '- BEGIN -'
END: Final[LiteralString] = '- END -'
PATTERN: Final[tuple[str, ...]] = (INFO, EXCEPTION, BEGIN, END)

# setup
UTILS: Final[List[str]] = [
    'sshpass', 'bridge-utils', 'curl',
    'openssl', 'snmp', 'lldpd',
    'nmap', 'jq', ]
