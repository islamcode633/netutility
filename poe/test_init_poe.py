"""
Verification of successful PoE init
 each time Switch boots up
"""

from api import CallProtocol
from methods import SyslogMethod
from aten_pdu.lib import read_cfg, AtenPDUClient


class Syslog:
    """ ... """
    def __init__(self):
        self.method = SyslogMethod()
        self._syslog_rpc = get_client()

    def get_history_status(self):
        """ ... """
        return self._syslog_rpc.request(self.method.GET_HISTORY_STATUS)

    def get_conf_server(self):
        """ ... """
        return self._syslog_rpc.request(self.method.GET_CONF_SERVER)

    def set_conf_server(self):
        """ ... """
        return self._syslog_rpc.request(self.method.SET_CONF_SERVER)


def start():
    pdu_client = AtenPDUClient(**read_cfg())
    syslog = Syslog()
    print(syslog.get_history_status())
    print(syslog.get_conf_server())
