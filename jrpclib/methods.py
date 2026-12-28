"""
Contains the methods needed to perform Get/Set requests
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PoEMethods:
    """
    :GET_INFO_PORT: get general information about ports
                    (voltage, PoE port ID, etc.)
    :SET_POE_ENABLE: activates the PoE function
    :SET_POWER_LIMIT: maximum power setting
    :SET_CHANGE_PORT_STATE: for changing the on/off state of a port
    """
    GET_POWER_TOTAL       = "poe.power.total.get"
    GET_POWER_PARAMETERS  = "poe.power.parameters.get"
    GET_POWER_LIMIT       = "poe.power.limit.get"
    GET_DEVICE_STATUS     = "poe.device.status.get"
    GET_PORT_PARAMS       = "poe.port.parameters.get"
    GET_ERROR_COUNTERS    = "poe.port.counters.get"
    GET_PORT_CLASS        = "poe.port.class.get"
    GET_POE_VERSION       = "poe.version.get"
    GET_INFO_CLASS_POWER  = "poe.power.class.info.get"
    GET_PORT_MEASUREMENTS = "poe.port.measurements.get"
    # Gi {port} -> resp['result']['Power']
    GET_INFO_PORT         = "poe.port.status.get"

    SET_POE_ENABLE        = "poe_enable.set"
    SET_POWER_LIMIT       = "poe.power.limit.set"
    # Gi {port} , {"Mode": "enabled"}
    SET_CHANGE_PORT_STATE = "poe.port.enable.mode.set"


@dataclass(frozen=True)
class TemperatureMethod:
    """ Obtaining information about the state of the temperature sensor """
    GET_SENSOR_INFO = "temp.sensor.info.get"
    GET_GROUP_INFO = "temp.group.info.get"
    GET_SENSOR_ALARM = "temp.sensor.alarm_temp.get"
    GET_SENSOR_STATUS = "temp.sensor.status.get"
    GET_LATEST_CHANGES_SENSOR = "temp.sensor.latest_measurement.get"


@dataclass(frozen=True)
class SyslogMethod:
    """ ... """
    #
    GET_HISTORY_STATUS = "syslog.status.history.get"
    #
    GET_CONF_SERVER = "syslog.config.server.get"
    SET_CONF_SERVER = "syslog.config.server.set"
    #
    GET_CONF_NOTIFY = "syslog.config.notifications.get"
    SET_CONF_NOTIFY = "syslog.config.notifications.set"
    ADD_CONF_NOTIFY = "syslog.config.notifications.add"
    DEL_CONF_NOTIFY = "syslog.config.notifications.del"
    #
    GET_HISTORY_CONTROL = "syslog.control.history.get"
    SET_HISTORY_CONTROL = "syslog.control.history.set"


@dataclass(frozen=True)
class BoardMethods:
    """ Endpoints """
    GET_BOARDS = 'fru.board.get'
    GET_STATUS_BOARD_INFO = 'systemUtility.status.boardinfo.get'
    GET_STATUS_IMAGE = 'firmware.status.image.get'
    GET_STATUS_SWITCH = 'firmware.status.switch.get'
