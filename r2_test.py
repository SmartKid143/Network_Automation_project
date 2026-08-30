from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# R2 / RouterB CONNECTION DETAILS
# ==========================================

router = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5002,
}


# Commands used to test and verify R2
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

    print("\nConnecting to RouterB (R2)...\n")

    connection = ConnectHandler(**router)

    print("==========================================")
    print("SUCCESS: Connected to R2")
    print("==========================================")


    # Enter enable mode only if a secret exists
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
    # TEST: PING R1
    # ==========================================

    print("\n===== TEST: PING R1 (10.12.12.1) =====\n")

    ping_output = connection.send_command(
        "ping 10.12.12.1 repeat 5",
        read_timeout=30
    )

    print(ping_output)


    print("\n==========================================")
    print("R2 TEST COMPLETED SUCCESSFULLY!")
    print("==========================================")


# ==========================================
# CONNECTION TIMEOUT
# ==========================================

except NetmikoTimeoutException:

    print("\nERROR: Connection to R2 timed out.")
    print("Check the GNS3 server IP and TELNET port 5002.")


# ==========================================
# AUTHENTICATION ERROR
# ==========================================

except NetmikoAuthenticationException:

    print("\nERROR: Authentication failed on R2.")
    print("Check username, password, and secret.")


# ==========================================
# OTHER ERRORS
# ==========================================

except Exception as error:

    print(f"\nUNEXPECTED ERROR: {error}")


# ==========================================
# DISCONNECT
# ==========================================

finally:

    if connection is not None:
        connection.disconnect()
        print("\nDisconnected from R2.")