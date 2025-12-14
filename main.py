import phonenumbers
from phonenumbers import geocoder, carrier, number_type

print("Phone Number Info Checker")
print("Example format: +2348012345678\n")

phone = input("Enter phone number: ").strip()

try:
    parsed = phonenumbers.parse(phone)

    if not phonenumbers.is_valid_number(parsed):
        print("Invalid phone number")
        exit()

    country = geocoder.description_for_number(parsed, "en")
    network = carrier.name_for_number(parsed, "en")
    num_type = phonenumbers.number_type(parsed)

    types = {
        0: "Fixed line",
        1: "Mobile",
        2: "Fixed or Mobile",
        3: "Toll Free",
        4: "Premium Rate",
        5: "Shared Cost",
        6: "VoIP",
        7: "Personal Number",
        8: "Pager",
        9: "UAN",
        10: "Unknown",
    }

    print("\n--- Phone Number Info ---")
    print("Valid: Yes")
    print("Country:", country)
    print("Carrier:", network if network else "Unknown")
    print("Type:", types.get(num_type, "Unknown"))

except Exception as e:
    print("Error:", e)
