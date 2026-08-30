from netmiko import ConnectHandler

# ==========================================
# R1 CONNECTION DETAILS
# ==========================================

R1 = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.221.128",
    "port": 5000,
    "username": "",
    "password": "",
    "secret": "",
}


try:
    # ==========================================
    # CONNECT TO R1
    # ==========================================

    print("\nConnecting to R1...\n")

    connection = ConnectHandler(**R1)

    print("==========================================")
    print("SUCCESS: Connected to R1")
    print("==========================================")


    # ==========================================
    # TEST 1: HOSTNAME
    # ==========================================

    print("\n===== TEST 1: HOSTNAME =====\n")

    output = connection.send_command("show running-config | include hostname")
    print(output)


    # ==========================================
    # TEST 2: INTERFACES
    # ==========================================

    print("\n===== TEST 2: IP INTERFACE BRIEF =====\n")

    output = connection.send_command("show ip interface brief")
    print(output)


    # ==========================================
    # TEST 3: VLAN SUBINTERFACES
    # ==========================================

    print("\n===== TEST 3: VLAN SUBINTERFACES =====\n")

    output = connection.send_command(
        "show running-config | section interface GigabitEthernet0/0"
    )
    print(output)


    # ==========================================
    # TEST 4: OSPF CONFIGURATION
    # ==========================================

    print("\n===== TEST 4: OSPF CONFIGURATION =====\n")

    output = connection.send_command("show ip protocols")
    print(output)


    # ==========================================
    # TEST 5: OSPF NEIGHBOR
    # ==========================================

    print("\n===== TEST 5: OSPF NEIGHBOR =====\n")

    output = connection.send_command("show ip ospf neighbor")
    print(output)


    # ==========================================
    # TEST 6: ROUTING TABLE
    # ==========================================

    print("\n===== TEST 6: ROUTING TABLE =====\n")

    output = connection.send_command("show ip route")
    print(output)


    # ==========================================
    # TEST 7: PING R2
    # ==========================================

    print("\n===== TEST 7: PING R2 =====\n")

    output = connection.send_command(
        "ping 10.12.12.2 repeat 5",
        read_timeout=30
    )
    print(output)


    # ==========================================
    # DISCONNECT
    # ==========================================

    connection.disconnect()

    print("\n==========================================")
    print("R1 TEST COMPLETED SUCCESSFULLY!")
    print("==========================================\n")


except Exception as error:

    print("\n==========================================")
    print("ERROR: R1 TEST FAILED")
    print("==========================================")
    print(error)