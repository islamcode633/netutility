"""
...
"""

from typing import Any, Final, Dict
from methods import BoardMethods, SyslogMethod
from common.utils import search_key
from api import CallProtocol


class BaseStatusBoard:
    """ Parent base class """
    _ENDPOINT: str = ""
    _FIELDS: Dict = {}
    _API = CallProtocol

    @classmethod
    def _fetch(cls) -> Any:
        """ Exec request board data from the switch """
        return cls._API.query(cls._ENDPOINT)

    @classmethod
    def get(cls, key: str) -> str:
        """ Retrieving the specified attribute of an object """
        if key not in cls._FIELDS:
            raise KeyError(f"{key} not found in {cls._FIELDS} !")
        return search_key(field=cls._FIELDS[key], resp=cls._fetch())

class StatusBoard(BaseStatusBoard):
    """ Info about: MAC addr, Serial number(CB) """
    _ENDPOINT: Final[str] = BoardMethods.GET_STATUS_BOARD_INFO
    _FIELDS: Dict[str, str] = {'mac': 'BoardMacAddress', 'serial': 'BoardSerial'}

class StatusSwitch(BaseStatusBoard):
    """ Info about: chip ID, product name, ports count, firmware version """
    _ENDPOINT: Final[str] = BoardMethods.GET_STATUS_SWITCH
    _FIELDS: Dict[str, str] = {'chip_id': 'ChipId', 'board_type': 'BoardType',
               'port_cnt': 'PortCnt', 'fw_version': 'Version'}

# class TemperatureMethod()
#       pass

# class PoE()
#       pass


class Syslog:
    """ ... """
    def __init__(self):
        self.method = SyslogMethod()
        self._api = CallProtocol

    def get_history_status(self):
        """ ... """
        return self._api.query(self.method.GET_HISTORY_STATUS)

    def get_conf_server(self):
        """ ... """
        return self._api.query(self.method.GET_CONF_SERVER)

    def set_conf_server(self):
        """ ... """
        return self._api.query(self.method.SET_CONF_SERVER)
