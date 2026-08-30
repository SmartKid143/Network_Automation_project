from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# SWITCHB / SW2 CONNECTION DETAILS
# ==========================================

switch = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5006,
}


# ==========================================
# SW2 VERIFICATION COMMANDS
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
    # CONNECT TO SW2
    # ==========================================

    print("\nConnecting to SwitchB (SW2)...\n")

    connection = ConnectHandler(**switch)

    # Refresh and detect the current prompt
    connection.set_base_prompt()

    print("==========================================")
    print("SUCCESS: Connected to SwitchB (SW2)")
    print("==========================================")


    # ==========================================
    # ENTER ENABLE MODE IF REQUIRED
    # ==========================================

    if switch["secret"]:
        connection.enable()
        connection.set_base_prompt()


    # ==========================================
    # RUN TESTS
    # ==========================================

    for command in verification_commands:

        print(f"\n===== {command.upper()} =====\n")

        # send_command_timing avoids prompt detection problems
        output = connection.send_command_timing(
            command,
            read_timeout=30
        )

        print(output)


    # ==========================================
    # TEST COMPLETED
    # ==========================================

    print("\n==========================================")
    print("SW2 TEST COMPLETED SUCCESSFULLY!")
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
        "SwitchB Telnet port (5006), and switch state."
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
        print("\nDisconnected from SW2.")