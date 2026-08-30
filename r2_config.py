from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# R2 / RouterB CONNECTION DETAILS
# ==========================================

R2 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5002,
}


connection = None

try:

    # ==========================================
    # CONNECT TO R2
    # ==========================================

    print("\nConnecting to RouterB...\n")

    connection = ConnectHandler(**R2)

    print("==========================================")
    print("SUCCESS: Connected to RouterB")
    print("==========================================")


    # ==========================================
    # R2 CONFIGURATION COMMANDS
    # ==========================================

    config_commands = [

        # --------------------------------------
        # HOSTNAME
        # --------------------------------------
        "hostname R2",


        # --------------------------------------
        # PHYSICAL INTERFACE TO SWITCH B
        # --------------------------------------
        "interface gigabitEthernet 0/0",
        "no ip address",
        "no shutdown",
        "exit",


        # --------------------------------------
        # VLAN 55 - STUDIO
        # Gateway: 172.23.55.1/24
        # --------------------------------------
        "interface gigabitEthernet 0/0.55",
        "encapsulation dot1Q 55",
        "ip address 172.23.55.1 255.255.255.0",
        "no shutdown",
        "exit",


        # --------------------------------------
        # VLAN 65 - ENGINEERING
        # Gateway: 172.23.65.1/24
        # --------------------------------------
        "interface gigabitEthernet 0/0.65",
        "encapsulation dot1Q 65",
        "ip address 172.23.65.1 255.255.255.0",
        "no shutdown",
        "exit",


        # --------------------------------------
        # CONNECTION FROM R2 TO R1
        # Network: 10.12.12.0/30
        # R2 IP:   10.12.12.2
        # --------------------------------------
        "interface gigabitEthernet 0/1",
        "ip address 10.12.12.2 255.255.255.252",
        "no shutdown",
        "exit",


        # --------------------------------------
        # OSPF CONFIGURATION
        # Process ID: 1
        # Area: 0
        # --------------------------------------
        "router ospf 1",
        "network 172.23.55.0 0.0.0.255 area 0",
        "network 172.23.65.0 0.0.0.255 area 0",
        "network 10.12.12.0 0.0.0.3 area 0",
        "exit",
    ]


    # ==========================================
    # SEND CONFIGURATION
    # ==========================================

    print("\nSending configuration to R2...\n")

    output = connection.send_config_set(config_commands)

    print("===== R2 CONFIGURATION OUTPUT =====\n")
    print(output)


    # ==========================================
    # REFRESH PROMPT
    # RouterB -> R2
    # ==========================================

    connection.set_base_prompt()


    # ==========================================
    # SAVE CONFIGURATION
    # ==========================================

    print("\nSaving configuration...\n")

    save_output = connection.save_config()

    print("===== CONFIGURATION SAVED =====\n")
    print(save_output)


    # ==========================================
    # VERIFY INTERFACES
    # ==========================================

    print("\n===== R2 IP INTERFACE BRIEF =====\n")

    interfaces = connection.send_command(
        "show ip interface brief"
    )

    print(interfaces)


    # ==========================================
    # VERIFY OSPF NEIGHBOR
    # ==========================================

    print("\n===== R2 OSPF NEIGHBOR =====\n")

    ospf_neighbor = connection.send_command(
        "show ip ospf neighbor"
    )

    print(ospf_neighbor)


    # ==========================================
    # PING R1
    # ==========================================

    print("\n===== PING R1 =====\n")

    ping_output = connection.send_command(
        "ping 10.12.12.1 repeat 5",
        read_timeout=30
    )

    print(ping_output)


    print("\n==========================================")
    print("R2 CONFIGURATION COMPLETED SUCCESSFULLY!")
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
        "RouterB TELNET port, and router state."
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