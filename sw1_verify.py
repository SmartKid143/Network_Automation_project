from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# SWITCHA / SW1 CONNECTION DETAILS
# ==========================================

switch = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5004,
}


# ==========================================
# SW1 VERIFICATION COMMANDS
# ==========================================

verification_commands = [
    "show running-config | include hostname",
    "show vlan brief",
    "show interfaces trunk",
    "show interfaces status",
]


connection = None

try:

    # ==========================================
    # CONNECT TO SWITCHA
    # ==========================================

    print("\nConnecting to SwitchA...\n")

    connection = ConnectHandler(**switch)

    print("==========================================")
    print("SUCCESS: Connected to SwitchA (SW1)")
    print("==========================================")


    # ==========================================
    # ENTER ENABLE MODE IF REQUIRED
    # ==========================================

    if switch["secret"]:
        connection.enable()


    # ==========================================
    # RUN VERIFICATION COMMANDS
    # ==========================================

    for command in verification_commands:

        print(f"\n===== {command.upper()} =====\n")

        output = connection.send_command(command)

        print(output)


    print("\n==========================================")
    print("SW1 VERIFICATION COMPLETED SUCCESSFULLY!")
    print("==========================================")


# ==========================================
# CONNECTION TIMEOUT ERROR
# ==========================================

except NetmikoTimeoutException:

    print("\n==========================================")
    print("CONNECTION TIMED OUT")
    print("==========================================")
    print(
        "Check the GNS3 server IP address, "
        "SwitchA Telnet port (5004), and switch state."
    )


# ==========================================
# AUTHENTICATION ERROR
# ==========================================

except NetmikoAuthenticationException:

    print("\n==========================================")
    print("AUTHENTICATION FAILED")
    print("==========================================")
    print(
        "Check the username, password, "
        "and enable password."
    )


# ==========================================
# OTHER ERRORS
# ==========================================

except Exception as error:

    print("\n==========================================")
    print("UNEXPECTED ERROR")
    print("==========================================")
    print(error)


# ==========================================
# DISCONNECT
# ==========================================

finally:

    if connection is not None:
        connection.disconnect()
        print("\nDisconnected from SwitchA.")