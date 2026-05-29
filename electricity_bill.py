def calculate_bill(units):
    if units <= 100:
        return units * 1.5
    elif units <= 200:
        return (100 * 1.5) + ((units - 100) * 2.5)
    elif units <= 300:
        return (100 * 1.5) + (100 * 2.5) + ((units - 200) * 4.0)
    else:
        return (100 * 1.5) + (100 * 2.5) + (100 * 4.0) + ((units - 300) * 6.0)

months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

file = open("electricity_data.txt", "r")

data = []

for line in file:
    values = line.strip().split(",")

    month = values[0]
    total_units = int(values[1])
    solar_units = int(values[2])

    non_solar_units = total_units - solar_units

    if non_solar_units < 0:
        non_solar_units = 0

    bill_with_solar = calculate_bill(non_solar_units)
    bill_without_solar = calculate_bill(total_units)
    savings = bill_without_solar - bill_with_solar

    data.append([
        month,
        total_units,
        solar_units,
        non_solar_units,
        bill_with_solar,
        bill_without_solar,
        savings
    ])

file.close()

user_month = input("Enter Month Name: ")

found = False

for i in range(len(data)):

    if data[i][0].lower() == user_month.lower():

        found = True

        print("\n------ Electricity Bill ------")
        print(f"Month              : {data[i][0]}")
        print(f"Total Units        : {data[i][1]}")
        print(f"Solar Units        : {data[i][2]}")
        print(f"Non-Solar Units    : {data[i][3]}")
        print("------------------------------")
        print(f"Bill WITHOUT Solar : Rs. {data[i][5]:.2f}")
        print(f"Bill WITH Solar    : Rs. {data[i][4]:.2f}")
        print(f"You SAVED          : Rs. {data[i][6]:.2f}")

        if i > 0:

            previous_bill = data[i - 1][4]
            current_bill = data[i][4]

            difference = current_bill - previous_bill

            print("\n--- Previous Month Comparison ---")
            print(f"Previous Month : {data[i - 1][0]}")
            print(f"Previous Bill  : Rs. {previous_bill:.2f}")

            if difference > 0:
                print(f"Bill Increased By : Rs. {difference:.2f}")

            elif difference < 0:
                print(f"Bill Decreased By : Rs. {-difference:.2f}")

            else:
                print("No Change In Bill")

        else:
            print("\nNo Previous Month Data Available")

        print("------------------------------")

if found == False:
    print("ENTER A VALID MONTH")
