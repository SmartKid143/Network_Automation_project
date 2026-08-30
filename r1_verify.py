from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# R1 CONNECTION DETAILS
# ==========================================

router = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5000,
}


# ==========================================
# R1 VERIFICATION COMMANDS
# ==========================================

verification_commands = [
    "show running-config | include hostname",
    "show ip interface brief",
    "show ip route",
    "show ip protocols",
    "show ip ospf neighbor",
]


connection = None

try:
    # ==========================================
    # CONNECT TO R1
    # ==========================================

    print("\nConnecting to R1...\n")

    connection = ConnectHandler(**router)

    print("==========================================")
    print("SUCCESS: Connected to R1")
    print("==========================================")

    # Enter privileged EXEC mode if enable password exists
    if router["secret"]:
        connection.enable()


    # ==========================================
    # RUN VERIFICATION COMMANDS
    # ==========================================

    for command in verification_commands:

        print(f"\n===== {command.upper()} =====\n")

        output = connection.send_command(command)

        print(output)


    # ==========================================
    # TEST CONNECTION TO R2
    # ==========================================

    print("\n===== PING R2 =====\n")

    ping_output = connection.send_command(
        "ping 10.12.12.2 repeat 5",
        read_timeout=30
    )

    print(ping_output)


    print("\n==========================================")
    print("R1 VERIFICATION COMPLETED SUCCESSFULLY!")
    print("==========================================")


# ==========================================
# CONNECTION ERROR
# ==========================================

except NetmikoTimeoutException:

    print("\n==========================================")
    print("CONNECTION TIMED OUT")
    print("==========================================")
    print(
        "Check the GNS3 server IP address, "
        "R1 TELNET port, and router state."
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

        print("\nDisconnected from R1.")