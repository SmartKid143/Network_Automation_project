from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# R2 CONNECTION DETAILS
# ==========================================

router = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5002,
}


# ==========================================
# VERIFICATION COMMANDS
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
    # CONNECT TO R2
    # ==========================================

    print("\nConnecting to R2...\n")

    connection = ConnectHandler(**router)

    print("==========================================")
    print("SUCCESS: Connected to R2")
    print("==========================================")


    # ==========================================
    # ENTER ENABLE MODE IF REQUIRED
    # ==========================================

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
    # TEST CONNECTION FROM R2 TO R1
    # ==========================================

    print("\n===== PING R1 =====\n")

    ping_output = connection.send_command(
        "ping 10.12.12.1 repeat 5",
        read_timeout=30
    )

    print(ping_output)


    # ==========================================
    # FINAL MESSAGE
    # ==========================================

    print("\n==========================================")
    print("R2 VERIFICATION COMPLETED SUCCESSFULLY!")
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
        "R2 TELNET port, and router state."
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
        print("\nDisconnected from R2.")