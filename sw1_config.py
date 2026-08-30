from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# SWITCHA CONNECTION DETAILS
# ==========================================

SW1 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5004,   # Change if SwitchA uses another port
}


connection = None

try:

    # ==========================================
    # CONNECT TO SWITCHA
    # ==========================================

    print("\nConnecting to SwitchA...\n")

    connection = ConnectHandler(**SW1)

    print("==========================================")
    print("SUCCESS: Connected to SwitchA")
    print("==========================================")


    # ==========================================
    # SWITCH CONFIGURATION
    # ==========================================

    config_commands = [

        # --------------------------------------
        # HOSTNAME
        # --------------------------------------
        "hostname SW1",


        # --------------------------------------
        # CREATE VLAN 55 - STUDIO
        # --------------------------------------
        "vlan 55",
        "name STUDIO",
        "exit",


        # --------------------------------------
        # CREATE VLAN 65 - ENGINEERING
        # --------------------------------------
        "vlan 65",
        "name ENGINEERING",
        "exit",


        # --------------------------------------
        # TRUNK PORT TO R1
        # --------------------------------------
        "interface gigabitEthernet 0/0",
        "switchport mode trunk",
        "switchport trunk allowed vlan 55,65",
        "no shutdown",
        "exit",


        # --------------------------------------
        # STUDIO PC PORT
        # --------------------------------------
        "interface gigabitEthernet 0/1",
        "switchport mode access",
        "switchport access vlan 55",
        "no shutdown",
        "exit",


        # --------------------------------------
        # ENGINEERING PC PORT
        # --------------------------------------
        "interface gigabitEthernet 0/2",
        "switchport mode access",
        "switchport access vlan 65",
        "no shutdown",
        "exit",
    ]


    # ==========================================
    # SEND CONFIGURATION
    # ==========================================

    print("\nSending configuration to SW1...\n")

    output = connection.send_config_set(config_commands)

    print("===== SWITCHA CONFIGURATION OUTPUT =====\n")
    print(output)


    # ==========================================
    # REFRESH PROMPT
    # SwitchA -> SW1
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
    # VERIFY VLANS
    # ==========================================

    print("\n===== VLAN VERIFICATION =====\n")

    vlan_output = connection.send_command(
        "show vlan brief"
    )

    print(vlan_output)


    # ==========================================
    # VERIFY TRUNK
    # ==========================================

    print("\n===== TRUNK VERIFICATION =====\n")

    trunk_output = connection.send_command(
        "show interfaces trunk"
    )

    print(trunk_output)


    print("\n==========================================")
    print("SW1 CONFIGURATION COMPLETED SUCCESSFULLY!")
    print("==========================================")


except NetmikoTimeoutException:

    print("\nERROR: Connection to SwitchA timed out.")
    print("Check the GNS3 server IP and SwitchA TELNET port.")


except NetmikoAuthenticationException:

    print("\nERROR: Authentication failed on SwitchA.")


except Exception as error:

    print(f"\nUNEXPECTED ERROR: {error}")


finally:

    if connection is not None:
        connection.disconnect()

        print("\nDisconnected from SW1.")