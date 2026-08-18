import itertools

# -------- Validate IPv4 Address --------
def is_valid_ip(parts):
    if len(parts) != 4:
        return False, "IPv4 address must contain 4 octets."

    for part in parts:
        if not part.isdigit():
            return False, "Each octet must contain only digits."

        num = int(part)

        if num < 0 or num > 255:
            return False, "Each octet must be between 0 and 255."

    return True, ""


# -------- Find Possible IPs from Digits --------
def find_possible_ips(digits):
    possible = set()

    if not digits.isdigit():
        return []

    # Generate permutations of the given digits
    for perm in itertools.permutations(digits):
        s = "".join(perm)

        # Try different ways to divide digits into 4 octets
        for a in range(1, len(s) - 2):
            for b in range(a + 1, len(s) - 1):
                for c in range(b + 1, len(s)):
                    parts = [
                        s[:a],
                        s[a:b],
                        s[b:c],
                        s[c:]
                    ]

                    if all(len(x) <= 3 for x in parts):
                        if all(int(x) <= 255 for x in parts):
                            ip = ".".join(x for x in parts)

                            valid, _ = is_valid_ip(parts)

                            if valid:
                                possible.add(ip)

    return sorted(possible)


# -------- IP Address Details --------
def ip_details(ip):
    parts = list(map(int, ip.split(".")))
    first = parts[0]

    # Determine IP Class
    if 1 <= first <= 126:
        ip_class = "A"
        subnet = "255.0.0.0"
        network = f"{parts[0]}.0.0.0"
        host = f"0.{parts[1]}.{parts[2]}.{parts[3]}"

    elif 128 <= first <= 191:
        ip_class = "B"
        subnet = "255.255.0.0"
        network = f"{parts[0]}.{parts[1]}.0.0"
        host = f"0.0.{parts[2]}.{parts[3]}"

    elif 192 <= first <= 223:
        ip_class = "C"
        subnet = "255.255.255.0"
        network = f"{parts[0]}.{parts[1]}.{parts[2]}.0"
        host = f"0.0.0.{parts[3]}"

    elif 224 <= first <= 239:
        ip_class = "D"
        subnet = "-"
        network = "-"
        host = "-"

    elif 240 <= first <= 255:
        ip_class = "E"
        subnet = "-"
        network = "-"
        host = "-"

    else:
        ip_class = "Invalid"
        subnet = "-"
        network = "-"
        host = "-"

    # Determine IP Type
    if ip == "255.255.255.255":
        ip_type = "Broadcast"

    elif first == 127:
        ip_type = "Loopback"

    elif first == 10:
        ip_type = "Private"

    elif first == 172 and 16 <= parts[1] <= 31:
        ip_type = "Private"

    elif first == 192 and parts[1] == 168:
        ip_type = "Private"

    elif first == 169 and parts[1] == 254:
        ip_type = "APIPA"

    elif 224 <= first <= 239:
        ip_type = "Multicast"

    elif 240 <= first <= 255:
        ip_type = "Reserved"

    elif ip == "0.0.0.0":
        ip_type = "Unspecified"

    else:
        ip_type = "Public"

    # -------- Display Information --------
    print("\n===================================")
    print("          IP ADDRESS ANALYZER")
    print("===================================")

    print("IP Address       :", ip)
    print("Class            :", ip_class)
    print("Type             :", ip_type)
    print("Default Subnet Mask :", subnet)

    if ip_class in ["A", "B", "C"]:
        print("Network Portion  :", network)
        print("Host Portion     :", host)

    print("\nBinary Representation")

    for num in parts:
        print(format(num, "08b"))

    # -------- Explanation --------
    print("\nExplanation")

    if ip_class == "A":
        print(f"The first octet is {first}.")
        print("Since it lies between 1 and 126, it belongs to Class A.")
        print("Class A is used for large networks.")

    elif ip_class == "B":
        print(f"The first octet is {first}.")
        print("Since it lies between 128 and 191, it belongs to Class B.")
        print("Class B is used for medium-sized networks.")

    elif ip_class == "C":
        print(f"The first octet is {first}.")
        print("Since it lies between 192 and 223, it belongs to Class C.")
        print("Class C is used for small networks.")

    elif ip_class == "D":
        print("This IP belongs to Class D.")
        print("Class D is used for multicast communication.")
        print("No default subnet mask is defined because it is not used for host addressing.")

    elif ip_class == "E":
        print("This IP belongs to Class E.")
        print("Class E is reserved for research and experimental purposes.")
        print("No default subnet mask is defined because it is not used for normal host communication.")

    print("\nWhat is a Subnet Mask?")
    print("A subnet mask is a 32-bit number that separates the network portion")
    print("from the host portion of an IP address.")

    print("===================================")


# -------- Main Program --------
while True:

    user_input = input("\nEnter an IPv4 Address: ").strip()

    if "." in user_input:

        parts = user_input.split(".")

        valid, reason = is_valid_ip(parts)

        if valid:
            ip_details(user_input)

        else:
            print("\nInvalid IP Address!")
            print("Reason:", reason)

    elif user_input.isdigit():

        possible = find_possible_ips(user_input)

        if len(possible) == 0:

            print("\nInvalid Input!")
            print("Reason: No valid IPv4 address can be formed from the given digits.")

        elif len(possible) == 1:

            print("\nDid you mean:", possible[0])

            choice = input("Confirm? (Y/N): ").upper()

            if choice == "Y":
                ip_details(possible[0])

            else:
                print("Please enter the IP address again with dots.")

        else:

            print("\nMultiple possible IP addresses found:\n")

            for i, ip in enumerate(possible, start=1):
                print(f"{i}. {ip}")

            try:
                choice = int(input("\nSelect the correct option: "))

                if 1 <= choice <= len(possible):
                    ip_details(possible[choice - 1])

                else:
                    print("Invalid option selected.")

            except ValueError:
                print("Please enter a valid number.")

    else:

        print("\nInvalid Input!")
        print("Reason: Only digits and dots are allowed.")

    again = input("\nDo you want to check another IP address? (Y/N): ").upper()

    if again != "Y":
        print("\nThank You for using IP Address Analyzer!")
        break
