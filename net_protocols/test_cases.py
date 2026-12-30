"""
Collection of test cases
Controlling the flow of tests  execution
"""

import os
import subprocess as sp
from time import sleep
from typing import List, Optional

from data import RemoteConnection
from objects import (
    IPv,
    LLDP,
    SSHConnect,
    NetPorts,
    ResetButton,
    RTC,
    SSL,
    BaseSNMPApi,
    SecondaryCall,
    Temperature
)
from common.utils import (
    test_result,
    verify_id_vlan,
    check_for_remote_connection,
    exec_method,
    exec_methods,
    generate_cookie,
    TestLogging
)
from common.exceptions import (
    RequiredVLANNotFoundError,
    HostNotAvailableError,
    CookieGenerateError,
    OpenHTTPSPortError,
    GenSSLCertError,
    ProcessError
)
from jrpclib import StatusSwitch, VersionBoard, StatusBoard
from methods import TemperatureMethod
from api import CallProtocol
from common.constants import (
    INFO, EXCEPTION,
    BEGIN, END,
    PAUSE,
    TIME_SPENT_SSH_CONN, TIME_SPENT_LOGGING, TIME_SPENT_EXEC_PDU_CMD
)
from common.utils import TEST_NAME_FMT


logger = TestLogging()


def headers_of_switch():
    """ Mock func for write fields in result_test.log """
    try:
        with RemoteConnection().init_conn_session() as ssh_conn:
            print(f"Board type: {StatusSwitch.get('board_type')}")
            print(f"Product version: {VersionBoard.get('prod_version')}")
            print(f"MAC: {StatusBoard.get('mac')}")
            print(f"Serial: {StatusBoard.get('serial')}")
            print(f"FW version: {StatusSwitch.get('fw_version')}")
            print(f"MCU: {ssh_conn.send_command('show mcu version')}")
            print(f"Chip ID: {StatusSwitch.get('chip_id')}")
            print(f"Port count: {StatusSwitch.get('port_cnt')}")
    except KeyError as e:
        print(f"{e}")


def ipv4_6_ctl() -> None:
    print(TEST_NAME_FMT('IPv4/6'))
    sleep(PAUSE)
    logger.record(BEGIN, 'IPv4/6')
    logger.record_and_flush(INFO, 'Trying init SSH session ...')
    with RemoteConnection().init_conn_session() as ssh_session:
        logger.record(INFO, 'SSH session established')
        nm800 = RemoteConnection()
        logger.record(INFO, 'Checking is ipv4 or ipv6 on switch net interface')
        clear_ip_stat, show_ip_stat, ping = IPv.check_ip_protocol_version(host=nm800.ipv4_switch)
        logger.record(INFO, 'Clear IPv4 system statistics')
        IPv.clear_ip_statistics(command=clear_ip_stat, ssh_session=ssh_session)
        logger.record(INFO, 'Displays current statistics packets')
        IPv.output_ip_statistics(command=show_ip_stat, ssh_session=ssh_session)
        logger.record(INFO, f'Sending ICMP packets via: {ping}')
        IPv.icmp_request(command=ping)
        logger.record(INFO, 'Display of statistics on received packets')
        IPv.output_ip_statistics(command=show_ip_stat, ssh_session=ssh_session)
        logger.record_and_flush(END)


def lldp_ctl() -> Optional[str]:
    print(TEST_NAME_FMT('LLDP'))
    sleep(PAUSE)
    logger.record(BEGIN, 'LLDP')
    try:
        logger.record(INFO, 'Getting info LLDP from Client')
        client: Optional[str] = LLDP.get_lldp_from_client()
        logger.record(INFO, 'Getting info LLDP from Switch')
        switch: Optional[str] = LLDP.get_lldp_from_switch()

        if client and switch:
            logger.record_and_flush(END)
            return client + switch
    except (ProcessError, FileNotFoundError, OSError) as e:
        print(f'{e}')
        logger.record_and_flush(EXCEPTION, f"{e}")


def ssh_ctl() -> Optional[str]:
    print(TEST_NAME_FMT('SSH'))
    sleep(PAUSE)
    logger.record(BEGIN, 'SSH')
    logger.record_and_flush(INFO, 'Trying init Telnet session ...')
    with RemoteConnection(type_conn='telnet').init_conn_session() as tn_connect:
        logger.record(INFO, 'Get information about the presence of a connection via ssh')
        raw: str = SSHConnect.get_info_about_ssh(tn_connect=tn_connect)
        logger.record(INFO, 'Checking ssh connection activity')
        reuslt: bool = SSHConnect.is_enabled(output=raw)
        if not reuslt:
            logger.record(INFO, 'Enable (software) remote access via SSH')
            SSHConnect.activate(tn_connect=tn_connect)

    logger.record_and_flush(INFO, 'Trying init SSH session ...')
    with RemoteConnection().init_conn_session() as ssh_connect:
        logger.record(INFO, 'SSH session established')
        logger.record_and_flush(END)
        return verify_id_vlan(connect=ssh_connect, test_case='SSH')


def mac_ethiface_of_host():
    """ ... """
    return '66:c2:63:79:62:e1'

def table_mac_addr_on_switch():
    """ ... """
    pass

def telnet_ctl() -> Optional[str]:
    print(TEST_NAME_FMT('Telnet'))
    sleep(PAUSE)
    #logger.record(BEGIN, 'Telnet')
    #logger.record_and_flush(INFO, 'Trying init Telnet session ...')
    with RemoteConnection(type_conn='telnet').init_conn_session() as tn_connect:
        mac = mac_ethiface_of_host()
        
        #logger.record(INFO, 'Telnet session established')
        #logger.record_and_flush(END)
        #return verify_id_vlan(connect=tn_connect, test_case='Telnet')


def net_ports_ctl() -> None:
    print(TEST_NAME_FMT('Port Activity') + '\n',
          'terminate the script [ CTRL + C ]\n')
    sleep(PAUSE)
    logger.record(BEGIN, 'Display Net Ports')
    try:
        ipaddr: str = '192.168.127.253'
        logger.record(INFO, 'Checking the availability of the switch')
        if NetPorts.checking_switch_availability(host=ipaddr):
            logger.record(INFO, 'Generates icmp network packets to send them to switch ports')
            while True:
                NetPorts.generate_icmp_packets(host=ipaddr)
        logger.record_and_flush(EXCEPTION, 'Switch is unreachable')
        raise HostNotAvailableError('Error: Host not available !')
    except KeyboardInterrupt:
        print('\nKeyboard interruption of script execution !')
        logger.record_and_flush(END, 'Keyboard interrupt')
    except HostNotAvailableError as e:
        print(f'{e}')
        logger.record_and_flush(EXCEPTION, 'The correct address for the switch '
                                'or network interface has not been set')


def dip_ctl() -> None:
    print(TEST_NAME_FMT('Dip-Switch'))
    sleep(PAUSE)
    logger.record(BEGIN, 'Dip-Switch')
    try:
        logger.record(INFO, 'Checking remote access via SSH')
        print(check_for_remote_connection())
        logger.record(INFO, 'The DIP switch is expected to be turned off within 30 seconds')
        print(' 30s - OFF Dip-Switch')
        sleep(30)
        print('Trying to connect remotely ... ')
        logger.record_and_flush(INFO, 'Reconnection after DIP turn Off')
        check_for_remote_connection()
    except Exception:
        logger.record(INFO, 'Expected connection error when the DIP switch is turned off')
        print('Expected error: TCP connection to device failed !')
        print(' 30s - ON Dip-Switch')
        sleep(30)
        logger.record(INFO, 'Expected dip switch turn On')
        logger.record(INFO, 'Checking remote access via SSH')
        remote_is_allowed = check_for_remote_connection().split()[-1]
        print(test_result('Dip-Switch', is_ok=remote_is_allowed == 'Allowed'))
        logger.record_and_flush(END)


def reset_ctl() -> None:
    print(TEST_NAME_FMT('Reset'))
    sleep(PAUSE)
    try:
        logger.record(BEGIN, 'Reset')
        logger.record(INFO, 'Trying init SSH session ...')
        with RemoteConnection().init_conn_session() as ssh_conn:
            execute_commands = ResetButton.run_commands_context_conn_session(ssh_conn=ssh_conn)
            vlans: str = 'show vlan all'
            logger.record(INFO, 'Output default VLANs interface on Switch')
            print(execute_commands(command=vlans))

            logger.record(INFO, 'Setting VLAN with ID 10')
            execute_commands(config_commands=[ 'vlan 10' ])
            logger.record(INFO, 'Checking is was added VLAN 10')
            if ResetButton.isadded_vlan(output=execute_commands(command=vlans)):
                logger.record_and_flush(INFO, 'Save the current conf to the startup conf')
                print(execute_commands(command='copy running-config startup-config'))
            else:
                logger.record_and_flush(EXCEPTION, 'Failed to add VLAN 10 on switch')
                raise RequiredVLANNotFoundError('Failed to add VLAN 10 on switch !')

        ResetButton.do_reconnect(short_reset=True, wait_for_reconnect=120)
        logger.record_and_flush(INFO, 'Re-init SSH session after Short Reset')
        with RemoteConnection().init_conn_session() as ssh_conn:
            execute_commands = ResetButton.run_commands_context_conn_session(ssh_conn=ssh_conn)
            logger.record(INFO, 'Output default VLANs interface on Switch after Short Reset')
            print(execute_commands(command=vlans))

        ResetButton.do_reconnect(long_reset=True, wait_for_reconnect=150)
        logger.record_and_flush(INFO, 'Re init SSH session after Long Reset')
        with RemoteConnection().init_conn_session() as ssh_conn:
            execute_commands = ResetButton.run_commands_context_conn_session(ssh_conn=ssh_conn)
            logger.record(INFO, 'Output default VLANs interface on Switch after Long Reset')
            print(output := execute_commands(command=vlans),
                test_result(name='Reset', is_ok=not ResetButton.isadded_vlan(output)))
        logger.record_and_flush(END)
    except ValueError as e:
        print(f'{e}')
        logger.record_and_flush(EXCEPTION, 'Converting date and time to Unix epoch')


def rtc_ctl() -> None:
    print(TEST_NAME_FMT('RTC'))
    sleep(PAUSE)
    logger.record(BEGIN, 'RTC')
    logger.record_and_flush(INFO, 'Init SSH session ...')
    with RemoteConnection().init_conn_session() as ssh_conn:
        logger.record(INFO, 'Setting date and time on Switch')
        default_dt: str = RTC.set_dt(ssh_conn=ssh_conn, flag='set_dt')

    # Off Switch (mock)
    # sleep(timer=30)
    # On Switch (mock)
    seconds: int = RTC.dt_to_unix(dt=default_dt)
    timer: int = RTC.counter_time() # 30s
    deviation: int = TIME_SPENT_SSH_CONN + TIME_SPENT_LOGGING + TIME_SPENT_EXEC_PDU_CMD
    total_time: int = timer + seconds + deviation

    print(f'\nSet time:     {default_dt}')
    # mock
    # while !ping:
    #   tick++
    # total_time += tick
    expected_time: Optional[str] = RTC.unix_to_dt(total_time=total_time)
    print(f'Expected time: {expected_time} [deviation by ~{deviation}s]')

    logger.record_and_flush(INFO, 'Re-init SSH session ...')
    with RemoteConnection().init_conn_session() as ssh_conn:
        logger.record(INFO, 'Checking current date and time on Switch')
        print(f'Current time: {RTC.set_dt(ssh_conn=ssh_conn)}')
    logger.record_and_flush(END)


def syslog_ctl() -> None:
    print(TEST_NAME_FMT('Syslog'))
    sleep(PAUSE)
    logger.record(BEGIN, 'Syslog')
    try:
        generate_cookie()
        def syslog() -> bool:
            """ ... """
            methods: dict[str, str] = {
                'clear_history': '{"id":"1","method":"syslog.control.history.set","params":[1, "all", {"Clear": true}]}',
                'get_current_history': '{"id":"1","method":"syslog.status.history.get","params":[]}',
                'get_current_interface': '{"id":"1","method":"ip.config.interface.get","params":[]}',
                'add_interface': '{"id":"1","method":"ip.config.interface.add","params":["VLAN 2"]}',
                'get_after_edit_interface': '{"id":"1","method":"ip.config.interface.get","params":[]}',
                'get_after_edit_history': '{"id":"1","method":"syslog.status.history.get","params":[]}',
            }
            for operation, method in methods.items():
                logger.record(INFO, f"{' '.join(operation.split('_'))}")
                print(f"{operation.replace('_', ' ')}: ",
                    exec_method(method=method, operation=operation), end='')
                sleep(1)
            return True
        print(test_result('Syslog', is_ok=syslog()))
        logger.record_and_flush(END)
    except (CookieGenerateError, sp.CalledProcessError) as e:
        print(f'{e}')
        logger.record_and_flush(EXCEPTION, f'{e}')


def ssl_ctl() -> None:
    print(TEST_NAME_FMT('SSL'))
    sleep(PAUSE)
    logger.record(BEGIN, 'SSL')
    methods: dict[str, str] = {
        'generate_ssl': '{"id":"1","method":"https.config.certGenerate.set","params":["Gererate": true]}',
        'active_https_mode': '{"id":"1","method":"https.config.global.set","params":[{"Mode": true, "RedirectToHttps": false}]}',
    }
    try:
        generate_cookie()
        logger.record(INFO, 'SSL certificate generation process on Switch')
        if SSL.exec_method(method=methods['generate_ssl']):
            print('Generated SSL certificates')
        else:
            raise GenSSLCertError('Error generating SSL certificates !')

        logger.record(INFO, 'Check status HTTPS port open/close')
        if SSL.is_open_https_port(ip=RemoteConnection().ipv4_switch):
            pass
        else:
            if SSL.exec_method(method=methods['active_https_mode']):
                print('HTTPS port: Open')
            else:
                raise OpenHTTPSPortError('Failed to open HTTPS port !')
        logger.record(INFO, 'Checking supported SSL encryption methods on Switch')
        print(test_result('SSL', is_ok=SSL.start_generate_sslcert()))
        logger.record_and_flush(END)
    except (GenSSLCertError, OpenHTTPSPortError,
            sp.CalledProcessError, FileNotFoundError) as e:
        print(f'{e}')
        logger.record_and_flush(EXCEPTION, f'{e}')


def snmp_ctl() -> None:
    print(TEST_NAME_FMT('SNMP'))
    sleep(3)
    logger.record(BEGIN, 'SNMP')
    try:
        generate_cookie()
        logger.record(INFO, 'Transferring control in bash and executing snmp.sh')
        script: List[str] = ['bash', f"{os.getcwd()}/scripts/snmp.sh"]
        if exec_methods(methods=BaseSNMPApi.ret_val(obj='methods')):
            sp.run(script, check=True)
            print(test_result('SNMP', is_ok=exec_methods(methods=SecondaryCall.ret_val(obj='methods'))))
        logger.record_and_flush(END)
    except (CookieGenerateError, sp.CalledProcessError, FileNotFoundError) as e:
        print(f'{e}')
        logger.record_and_flush(EXCEPTION, f'{e}')

#TODO
# add logger after FIX bug with unpackt
def temp_ctl() -> None:
    """ Test Case: Checking Temperature """
    print('--- Start Temperature ---')
    sleep(PAUSE)
    client: CallProtocol = CallProtocol
    methods: TemperatureMethod = TemperatureMethod()
    cpu, phy1, phy2 = client.query(methods.GET_LATEST_CHANGES_SENSOR)
    try:
        temp_cpu: float = cpu['val']['Temp']
        temp_phy1: float = phy1['val']['Temp']
        temp_phy2: float = phy2['val']['Temp']
        if Temperature.is_cpu_ok(temp_cpu) \
            and Temperature.is_phy_ok(temp_phy1) \
            and Temperature.is_phy_ok(temp_phy2):
            print(f'CPU:  {temp_cpu} °C \nPHY1: {temp_phy1} °C \nPHY2: {temp_phy2} °C')
            test_result('Temperature', is_ok=True)
            return
        test_result('Temperature', is_ok=False)
    except KeyError:
        print('Error: keys <val> or <Temp> not found !')
        # logger
