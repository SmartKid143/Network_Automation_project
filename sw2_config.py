from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# ==========================================
# SWITCHB / SW2 CONNECTION DETAILS
# ==========================================

SW2 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5006,
}


connection = None

try:

    # ==========================================
    # CONNECT TO SWITCHB
    # ==========================================

    print("\nConnecting to SwitchB...\n")

    connection = ConnectHandler(**SW2)

    print("==========================================")
    print("SUCCESS: Connected to SwitchB")
    print("==========================================")


    # ==========================================
    # SW2 CONFIGURATION COMMANDS
    # ==========================================

    config_commands = [

        # HOSTNAME
        "hostname SW2",


        # VLAN 55 - STUDIO
        "vlan 55",
        "name STUDIO",
        "exit",


        # VLAN 65 - ENGINEERING
        "vlan 65",
        "name ENGINEERING",
        "exit",


        # --------------------------------------
        # TRUNK PORT TO R2
        # --------------------------------------
        "interface gigabitEthernet 0/0",
        "switchport mode trunk",
        "switchport trunk allowed vlan 55,65",
        "no shutdown",
        "exit",


        # --------------------------------------
        # STUDIO PC - VLAN 55
        # --------------------------------------
        "interface gigabitEthernet 0/1",
        "switchport mode access",
        "switchport access vlan 55",
        "no shutdown",
        "exit",


        # --------------------------------------
        # ENGINEERING PC - VLAN 65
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

    print("\nSending configuration to SW2...\n")

    output = connection.send_config_set(config_commands)

    print("===== SWITCHB CONFIGURATION OUTPUT =====\n")
    print(output)


    # ==========================================
    # REFRESH PROMPT
    # SwitchB -> SW2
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
    # VERIFY VLANs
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
    print("SW2 CONFIGURATION COMPLETED SUCCESSFULLY!")
    print("==========================================")


except NetmikoTimeoutException:

    print("\nERROR: Connection to SwitchB timed out.")
    print("Check the GNS3 server IP and Telnet port 5006.")


except NetmikoAuthenticationException:

    print("\nERROR: Authentication failed on SwitchB.")


except Exception as error:

    print(f"\nUNEXPECTED ERROR: {error}")


finally:

    if connection is not None:
        connection.disconnect()
        print("\nDisconnected from SW2.")