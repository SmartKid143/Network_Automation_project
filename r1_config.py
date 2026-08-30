from netmiko import ConnectHandler

# ==========================================
# R1 (RouterA) CONNECTION DETAILS
# ==========================================

R1 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "port": 5000,
    "username": "",
    "password": "",
    "secret": "",
}


# ==========================================
# CONNECT TO R1
# ==========================================

print("Connecting to RouterA...")

connection = ConnectHandler(**R1)


# ==========================================
# R1 CONFIGURATION COMMANDS
# ==========================================

config_commands = [

    # --------------------------------------
    # HOSTNAME
    # --------------------------------------
    "hostname R1",


    # --------------------------------------
    # PHYSICAL INTERFACE TO SWITCH A
    # --------------------------------------
    "interface gigabitEthernet 0/0",
    "no ip address",
    "no shutdown",
    "exit",


    # --------------------------------------
    # VLAN 55 - STUDIO
    # Gateway: 172.22.55.1/24
    # --------------------------------------
    "interface gigabitEthernet 0/0.55",
    "encapsulation dot1Q 55",
    "ip address 172.22.55.1 255.255.255.0",
    "no shutdown",
    "exit",


    # --------------------------------------
    # VLAN 65 - ENGINEERING
    # Gateway: 172.22.65.1/24
    # --------------------------------------
    "interface gigabitEthernet 0/0.65",
    "encapsulation dot1Q 65",
    "ip address 172.22.65.1 255.255.255.0",
    "no shutdown",
    "exit",


    # --------------------------------------
    # CONNECTION FROM R1 TO R2
    # Network: 10.12.12.0/30
    # R1 IP:   10.12.12.1
    # --------------------------------------
    "interface gigabitEthernet 0/1",
    "ip address 10.12.12.1 255.255.255.252",
    "no shutdown",
    "exit",


    # --------------------------------------
    # OSPF CONFIGURATION
    # Process ID: 1
    # Area: 0
    # --------------------------------------
    "router ospf 1",
    "network 172.22.55.0 0.0.0.255 area 0",
    "network 172.22.65.0 0.0.0.255 area 0",
    "network 10.12.12.0 0.0.0.3 area 0",
    "exit",
]


# ==========================================
# SEND CONFIGURATION
# ==========================================

print("\nSending configuration to R1...\n")

output = connection.send_config_set(config_commands)

print("===== R1 CONFIGURATION OUTPUT =====\n")
print(output)


# ==========================================
# REFRESH PROMPT
# IMPORTANT: HOSTNAME CHANGED
# RouterA -> R1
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
# VERIFY CONFIGURATION
# ==========================================

print("\n===== IP INTERFACE BRIEF =====\n")

verify_interfaces = connection.send_command(
    "show ip interface brief"
)

print(verify_interfaces)


print("\n===== OSPF CONFIGURATION =====\n")

verify_ospf = connection.send_command(
    "show ip protocols"
)

print(verify_ospf)


print("\n===== ROUTING TABLE =====\n")

verify_routes = connection.send_command(
    "show ip route"
)

print(verify_routes)


# ==========================================
# DISCONNECT
# ==========================================

connection.disconnect()

print("\n==========================================")
print("R1 CONFIGURATION COMPLETED SUCCESSFULLY!")
print("==========================================")