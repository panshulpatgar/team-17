# DonateWise - Charity Donation and Volunteer Management System

import csv
import json
import os



donors = {}
campaigns = {}
volunteers = {}
beneficiaries = {}

money_donations = []
item_donations = []
requests = []
distributions = []
volunteer_hours = []

inventory = {}

categories = ["Education", "Food Support", "Clothing",
              "Healthcare", "Disaster Relief"]

folder = os.path.dirname(os.path.abspath(__file__))

def positive_number():
    while True:
        try:
            n = int(input("Enter value: "))

            if n > 0:
                return n
            else:
                print("Enter a positive number")

        except ValueError:
            print("Enter a valid number")


def get_id(data, name):
    id = input("Enter " + name + " ID: ")

    if id in data:
        return id
    else:
        print(name, "not found")
        return None


def unique_id(data, name):
    id = input("Enter " + name + " ID: ")

    if id in data:
        print("ID already exists")
        return None

    return id



# SUBSECTION A
# DONOR, CAMPAIGN AND VOLUNTEER MANAGEMENT


# 1. Register donor

def add_donor():
    id = unique_id(donors, "Donor")

    if id is None:
        return

    name = input("Enter Donor Name: ")
    phone = input("Enter Contact Number: ")
    email = input("Enter Email: ")
    category = input("Enter Donor Category: ")

    donors[id] = [name, phone, email, category]

    print("Donor registered successfully")


# 2. Create campaign

def add_campaign():
    id = unique_id(campaigns, "Campaign")

    if id is None:
        return

    name = input("Enter Campaign Name: ")
    objective = input("Enter Objective: ")

    print("Campaign Categories:")
    print(categories)

    category = input("Enter Category: ")

    if category not in categories:
        print("Invalid category")
        return

    start = input("Enter Start Date (YYYY-MM-DD): ")
    end = input("Enter End Date (YYYY-MM-DD): ")

    print("Enter Target Amount:")
    target = positive_number()

    print("Enter Item Target:")
    item_target = positive_number()

    status = input("Enter Campaign Status: ")

    campaigns[id] = [name, objective, category,
                     start, end, target, item_target, status]

    print("Campaign created successfully")


# 3. Register volunteer

def add_volunteer():
    id = unique_id(volunteers, "Volunteer")

    if id is None:
        return

    name = input("Enter Volunteer Name: ")
    phone = input("Enter Contact Number: ")
    skill = input("Enter Skill Category: ")
    availability = input("Enter Availability: ")

    volunteers[id] = [name, phone, skill, availability]

    print("Volunteer registered successfully")


# 4. Register beneficiary

def add_beneficiary():
    id = unique_id(beneficiaries, "Beneficiary")

    if id is None:
        return

    name = input("Enter Name/Organization: ")
    location = input("Enter Location: ")
    contact = input("Enter Contact Person: ")
    category = input("Enter Support Category: ")

    beneficiaries[id] = [name, location, contact, category]

    print("Beneficiary registered successfully")


# 5. Display records

def display(data):
    if len(data) == 0:
        print("No records found")

    else:
        for id in data:
            print("ID:", id, "Details:", data[id])


# 6. Search record

def search(data):
    id = input("Enter ID to search: ")

    if id in data:
        print("Record found:", data[id])
    else:
        print("Record not found")


# 7. Update record

def update(data):
    id = input("Enter ID to update: ")

    if id in data:
        print("Current details:", data[id])

        for i in range(len(data[id])):
            print("Current value:", data[id][i])

            value = input("Enter new value (Enter to skip): ")

            if value != "":
                data[id][i] = value

        print("Record updated successfully")

    else:
        print("Record not found")


# 8. Delete record

def delete(data):
    id = input("Enter ID to delete: ")

    if id not in data:
        print("Record not found")
        return


    if data is donors:
        for d in money_donations + item_donations:
            if d[1] == id:
                print("Donor has donation records")
                return

    elif data is campaigns:
        for d in money_donations + item_donations:
            if d[2] == id:
                print("Campaign has donation records")
                return

        for r in requests:
            if r[2] == id:
                print("Campaign has requests")
                return

        for v in volunteer_hours:
            if v[1] == id:
                print("Campaign has volunteer assignments")
                return

    elif data is beneficiaries:
        for r in requests:
            if r[1] == id:
                print("Beneficiary has requests")
                return

        for d in distributions:
            if d[1] == id:
                print("Beneficiary has distributions")
                return

    elif data is volunteers:
        for v in volunteer_hours:
            if v[0] == id:
                print("Volunteer has assignments")
                return

        for d in distributions:
            if d[5] == id:
                print("Volunteer has distributions")
                return

    del data[id]

    print("Record deleted successfully")



# SUBSECTION B
# DONATION AND RESOURCE DISTRIBUTION MANAGEMENT


# 1. Monetary donation

def money_donation():
    id = input("Enter Donation ID: ")

    for d in money_donations:
        if d[0] == id:
            print("Donation ID already exists")
            return

    donor = get_id(donors, "Donor")
    campaign = get_id(campaigns, "Campaign")

    if donor is None or campaign is None:
        return

    print("Enter Donation Amount:")
    amount = positive_number()

    date = input("Enter Date (YYYY-MM-DD): ")
    mode = input("Enter Payment Mode: ")

    money_donations.append([id, donor, campaign,
                            amount, date, mode])

    print("Money donation recorded")

    # Donation acknowledgement

    print("\n--- Donation Acknowledgement ---")
    print("Donation ID:", id)
    print("Donor Name:", donors[donor][0])
    print("Campaign:", campaigns[campaign][0])
    print("Amount: Rs.", amount)
    print("Date:", date)
    print("Thank you for your contribution!")


# 2. Item donation

def item_donation():
    id = input("Enter Item Donation ID: ")

    for d in item_donations:
        if d[0] == id:
            print("Item Donation ID already exists")
            return

    donor = get_id(donors, "Donor")
    campaign = get_id(campaigns, "Campaign")

    if donor is None or campaign is None:
        return

    item = input("Enter Item Category: ").lower()

    print("Enter Quantity:")
    quantity = positive_number()

    unit = input("Enter Unit: ").lower()
    date = input("Enter Date (YYYY-MM-DD): ")

    item_donations.append([id, donor, campaign, item,
                           quantity, unit, date])

    key = (item, unit)

    if key in inventory:
        inventory[key] += quantity
    else:
        inventory[key] = quantity

    print("Item donation recorded")
    print("Inventory updated")

    # Donation acknowledgement

    print("\n--- Item Donation Acknowledgement ---")
    print("Donor Name:", donors[donor][0])
    print("Campaign:", campaigns[campaign][0])
    print("Item:", item)
    print("Quantity:", quantity, unit)
    print("Thank you for your contribution!")


# 3. Display inventory

def show_inventory():
    if not inventory:
        print("Inventory is empty")
        return

    print("\n--- Available Inventory ---")

    for key in inventory:
        print("Item:", key[0])
        print("Quantity:", inventory[key])
        print("Unit:", key[1])
        print()


# 4. Beneficiary request

def add_request():
    id = input("Enter Request ID: ")

    for r in requests:
        if r[0] == id:
            print("Request ID already exists")
            return

    beneficiary = get_id(beneficiaries, "Beneficiary")
    campaign = get_id(campaigns, "Campaign")

    if beneficiary is None or campaign is None:
        return

    item = input("Enter Item Category: ").lower()

    print("Enter Required Quantity:")
    quantity = positive_number()

    date = input("Enter Request Date: ")
    unit = input("Enter Unit: ").lower()

    requests.append([id, beneficiary, campaign, item,
                     quantity, date, unit])

    print("Request recorded successfully")


# 5. Resource distribution

def distribute():
    id = input("Enter Distribution ID: ")

    for d in distributions:
        if d[0] == id:
            print("Distribution ID already exists")
            return

    beneficiary = get_id(beneficiaries, "Beneficiary")
    volunteer = get_id(volunteers, "Volunteer")

    if beneficiary is None or volunteer is None:
        return

    item = input("Enter Item Category: ").lower()
    unit = input("Enter Unit: ").lower()

    key = (item, unit)

    if key not in inventory:
        print("Item not available")
        return

    print("Available Stock:", inventory[key], unit)

    print("Enter Quantity to Distribute:")
    quantity = positive_number()

    if quantity > inventory[key]:
        print("Not enough stock")
        return

    date = input("Enter Distribution Date: ")

    inventory[key] -= quantity

    distributions.append([id, beneficiary, item,
                          quantity, date, volunteer, unit])

    print("Distribution successful")
    print("Remaining Stock:", inventory[key])

    # Distribution receipt

    print("\n--- Distribution Receipt ---")
    print("Distribution ID:", id)
    print("Beneficiary:", beneficiaries[beneficiary][0])
    print("Item:", item)
    print("Quantity:", quantity, unit)
    print("Volunteer:", volunteers[volunteer][0])
    print("Date:", date)


# 6. Assign volunteer

def assign_volunteer():
    volunteer = get_id(volunteers, "Volunteer")
    campaign = get_id(campaigns, "Campaign")

    if volunteer is None or campaign is None:
        return

    print("Enter Volunteer Hours:")
    hours = positive_number()

    volunteer_hours.append([volunteer, campaign, hours])

    print("Volunteer assigned successfully")


# 7. Campaign progress

def campaign_progress():
    campaign = get_id(campaigns, "Campaign")

    if campaign is None:
        return

    money = 0
    items = 0

    for d in money_donations:
        if d[2] == campaign:
            money += d[3]

    for d in item_donations:
        if d[2] == campaign:
            items += d[4]

    target = int(campaigns[campaign][5])
    item_target = int(campaigns[campaign][6])

    print("\n--- Campaign Progress ---")
    print("Campaign:", campaigns[campaign][0])
    print("Money Collected:", money)
    print("Money Target:", target)

    print("Money Achievement:",
          round(money / target * 100, 2), "%")

    print("Items Collected:", items)
    print("Item Target:", item_target)

    print("Item Achievement:",
          round(items / item_target * 100, 2), "%")


# 8. Donation acknowledgement

def acknowledgement():
    donor = get_id(donors, "Donor")

    if donor is None:
        return

    print("\n--- Donation Acknowledgement ---")
    print("Donor Name:", donors[donor][0])

    for d in money_donations:
        if d[1] == donor:
            print("Campaign:", d[2])
            print("Amount: Rs.", d[3])
            print("Date:", d[4])

    for d in item_donations:
        if d[1] == donor:
            print("Item:", d[3])
            print("Quantity:", d[4], d[5])

    print("Thank you for your contribution!")



# SUBSECTION C
# CAMPAIGN AND DONATION ANALYTICS


# 1. Total monetary donations

def total_donations():
    print("\n--- Campaign-wise Donations ---")

    for c in campaigns:
        total = 0

        for d in money_donations:
            if d[2] == c:
                total += d[3]

        print(campaigns[c][0], ":", total)

    print("\n--- Donor Category-wise Donations ---")

    totals = {}

    for d in money_donations:
        donor = d[1]
        category = donors[donor][3]

        if category in totals:
            totals[category] += d[3]
        else:
            totals[category] = d[3]

    for category in totals:
        print(category, ":", totals[category])


# 2. Top 3 campaigns

def top_campaigns():
    result = []

    print("1. Based on Money")
    print("2. Based on Item Quantity")

    choice = input("Enter Choice: ")

    if choice not in ["1", "2"]:
        print("Invalid choice")
        return

    for c in campaigns:
        total = 0

        if choice == "1":

            for d in money_donations:
                if d[2] == c:
                    total += d[3]

        elif choice == "2":

            for d in item_donations:
                if d[2] == c:
                    total += d[4]

        result.append([campaigns[c][0], total])

    result.sort(key=lambda x: x[1], reverse=True)

    print("\n--- Top 3 Campaigns ---")

    for i in range(min(3, len(result))):
        print(i + 1, result[i][0], result[i][1])


# 3. Target achievement

def target_achievement():
    campaign = get_id(campaigns, "Campaign")

    if campaign is None:
        return

    total = 0

    for d in money_donations:
        if d[2] == campaign:
            total += d[3]

    target = int(campaigns[campaign][5])

    percentage = total / target * 100

    print("Campaign:", campaigns[campaign][0])
    print("Target:", target)
    print("Collected:", total)
    print("Achievement:", round(percentage, 2), "%")


# 4. Highest contributing donor

def highest_donor():
    contribution = {}

    for d in money_donations:
        donor = d[1]
        amount = d[3]

        if donor in contribution:
            contribution[donor] += amount
        else:
            contribution[donor] = amount

    if not contribution:
        print("No donations found")
        return

    highest = max(contribution, key=contribution.get)

    print("Highest Donor:", donors[highest][0])
    print("Total Contribution:", contribution[highest])


# 5. Inventory report

def inventory_report():
    print("\n--- Inventory Report ---")

    for key in inventory:
        item = key[0]
        unit = key[1]
        distributed = 0

        for d in distributions:
            if d[2] == item and d[6] == unit:
                distributed += d[3]

        print("Item:", item)
        print("Available:", inventory[key])
        print("Distributed:", distributed)
        print("Unit:", unit)
        print()


# 6. Pending beneficiary requests

def pending_requests():
    print("\n--- Pending Requests ---")

    remaining = []

    for d in distributions:
        remaining.append(d[3])

    found = False

    for r in requests:
        required = r[4]

        for i in range(len(distributions)):
            d = distributions[i]

            if (d[1] == r[1] and
                d[2] == r[3] and
                d[6] == r[6]):

                used = min(required, remaining[i])

                required -= used
                remaining[i] -= used

        if required > 0:
            print("Request ID:", r[0])
            print("Beneficiary:", r[1])
            print("Item:", r[3])
            print("Pending Quantity:", required, r[6])

            found = True

    if not found:
        print("No pending requests")


# 7. Volunteer participation report

def volunteer_report():
    print("\n--- Volunteer Report ---")

    for c in campaigns:
        hours = 0
        count = 0

        for v in volunteer_hours:
            if v[1] == c:
                hours += v[2]
                count += 1

        print("Campaign:", campaigns[c][0])
        print("Volunteer Assignments:", count)
        print("Total Hours:", hours)


# 8. Monthly donation trends

def monthly_trends():
    monthly = {}
    category_total = {}

    for d in money_donations:

        # Extract month from YYYY-MM-DD

        month = d[4][:7]

        if month in monthly:
            monthly[month] += d[3]
        else:
            monthly[month] = d[3]

        category = campaigns[d[2]][2]

        if category in category_total:
            category_total[category] += d[3]
        else:
            category_total[category] = d[3]

    print("\n--- Monthly Donations ---")

    for month in sorted(monthly):
        print(month, ":", monthly[month])

    print("\n--- Category-wise Donations ---")

    for category in category_total:
        print(category, ":", category_total[category])



# SUBSECTION D
# REPORTS AND DATA MANAGEMENT


# 1. Save dictionary data in CSV

def save_csv(filename, data):
    path = os.path.join(folder, filename)

    with open(path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Details"])

        for id in data:
            writer.writerow([id, json.dumps(data[id])])


# 2. Load dictionary data from CSV

def load_csv(filename):
    data = {}

    path = os.path.join(folder, filename)

    try:
        with open(path, "r") as file:
            reader = csv.reader(file)

            next(reader, None)

            for row in reader:
                data[row[0]] = json.loads(row[1])

    except FileNotFoundError:
        pass

    return data


# 3. Save data in JSON

def save_json(filename, data):
    path = os.path.join(folder, filename)

    with open(path, "w") as file:
        json.dump(data, file, indent=4)


# 4. Load data from JSON

def load_json(filename):
    path = os.path.join(folder, filename)

    try:
        with open(path, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


# 5. Save all records

def save_all():
    save_csv("donors.csv", donors)
    save_csv("campaigns.csv", campaigns)
    save_csv("volunteers.csv", volunteers)
    save_csv("beneficiaries.csv", beneficiaries)

    save_json("money_donations.json", money_donations)
    save_json("item_donations.json", item_donations)
    save_json("requests.json", requests)
    save_json("distributions.json", distributions)
    save_json("volunteer_hours.json", volunteer_hours)

    print("All records saved successfully")


# 6. Load all records

def load_all():
    global donors, campaigns, volunteers, beneficiaries
    global money_donations, item_donations, requests
    global distributions, volunteer_hours, inventory

    donors = load_csv("donors.csv")
    campaigns = load_csv("campaigns.csv")
    volunteers = load_csv("volunteers.csv")
    beneficiaries = load_csv("beneficiaries.csv")

    money_donations = load_json("money_donations.json")
    item_donations = load_json("item_donations.json")
    requests = load_json("requests.json")
    distributions = load_json("distributions.json")
    volunteer_hours = load_json("volunteer_hours.json")

    # Rebuild inventory from saved records

    inventory = {}

    for d in item_donations:
        key = (d[3], d[5])

        if key in inventory:
            inventory[key] += d[4]
        else:
            inventory[key] = d[4]

    for d in distributions:
        key = (d[2], d[6])

        if key in inventory:
            inventory[key] -= d[3]


# 7. Donor-wise contribution report

def donor_report():
    donor = get_id(donors, "Donor")

    if donor is None:
        return

    print("\n--- Donor Report ---")
    print("Donor Name:", donors[donor][0])

    total = 0

    print("\nMonetary Donations:")

    for d in money_donations:
        if d[1] == donor:
            print("Campaign:", d[2])
            print("Amount:", d[3])
            print("Date:", d[4])

            total += d[3]

    print("\nItem Donations:")

    for d in item_donations:
        if d[1] == donor:
            print("Item:", d[3])
            print("Quantity:", d[4], d[5])

    print("Total Money Donated:", total)


# 8. Beneficiary-wise distribution report

def beneficiary_report():
    b = get_id(beneficiaries, "Beneficiary")

    if b is None:
        return

    print("\n--- Beneficiary Report ---")
    print("Name:", beneficiaries[b][0])

    found = False

    for d in distributions:
        if d[1] == b:
            print("Item:", d[2])
            print("Quantity:", d[3], d[6])
            print("Date:", d[4])
            print("Volunteer ID:", d[5])

            found = True

    if not found:
        print("No distributions found")


# 9. Overall organization report

def overall_report():
    total_money = 0
    total_hours = 0

    for d in money_donations:
        total_money += d[3]

    for v in volunteer_hours:
        total_hours += v[2]

    print("\nOVERALL REPORT")

    print("Total Donors:", len(donors))
    print("Total Campaigns:", len(campaigns))
    print("Total Volunteers:", len(volunteers))
    print("Total Beneficiaries:", len(beneficiaries))

    print("Money Donations:", len(money_donations))
    print("Total Money Collected:", total_money)

    print("Item Donations:", len(item_donations))
    print("Distributions:", len(distributions))
    print("Total Requests:", len(requests))
    print("Volunteer Hours:", total_hours)

    show_inventory()
    pending_requests()



# MANAGEMENT MENU - SUBSECTION A


def management_menu():
    while True:
        print("\n===== Management Menu =====")
        print("1. Add Donor")
        print("2. Add Campaign")
        print("3. Add Volunteer")
        print("4. Add Beneficiary")
        print("5. Display Records")
        print("6. Search Record")
        print("7. Update Record")
        print("8. Delete Record")
        print("9. Back")

        ch = input("Enter Choice: ")

        if ch == "1":
            add_donor()

        elif ch == "2":
            add_campaign()

        elif ch == "3":
            add_volunteer()

        elif ch == "4":
            add_beneficiary()

        elif ch in ["5", "6", "7", "8"]:

            print("1. Donor")
            print("2. Campaign")
            print("3. Volunteer")
            print("4. Beneficiary")

            choice = input("Select Record: ")

            if choice == "1":
                data = donors
            elif choice == "2":
                data = campaigns
            elif choice == "3":
                data = volunteers
            elif choice == "4":
                data = beneficiaries
            else:
                print("Invalid choice")
                continue

            if ch == "5":
                display(data)
            elif ch == "6":
                search(data)
            elif ch == "7":
                update(data)
            elif ch == "8":
                delete(data)

        elif ch == "9":
            break

        else:
            print("Invalid choice")



# ANALYTICS MENU - SUBSECTION C



def analytics_menu():
    while True:
        print("\n===== Campaign Analytics =====")
        print("1. Total Donations")
        print("2. Top 3 Campaigns")
        print("3. Target Achievement")
        print("4. Highest Donor")
        print("5. Inventory Report")
        print("6. Pending Requests")
        print("7. Volunteer Report")
        print("8. Monthly Trends")
        print("9. Back")

        ch = input("Enter Choice: ")

        if ch == "1":
            total_donations()

        elif ch == "2":
            top_campaigns()

        elif ch == "3":
            target_achievement()

        elif ch == "4":
            highest_donor()

        elif ch == "5":
            inventory_report()

        elif ch == "6":
            pending_requests()

        elif ch == "7":
            volunteer_report()

        elif ch == "8":
            monthly_trends()

        elif ch == "9":
            break

        else:
            print("Invalid choice")



# REPORT MENU - SUBSECTION D



def report_menu():
    while True:
        print("\n===== Reports Menu =====")
        print("1. Donor Report")
        print("2. Beneficiary Report")
        print("3. Campaign Progress")
        print("4. Inventory Report")
        print("5. Pending Requests")
        print("6. Volunteer Report")
        print("7. Overall Report")
        print("8. Save All Records")
        print("9. Back")

        ch = input("Enter Choice: ")

        if ch == "1":
            donor_report()

        elif ch == "2":
            beneficiary_report()

        elif ch == "3":
            campaign_progress()

        elif ch == "4":
            inventory_report()

        elif ch == "5":
            pending_requests()

        elif ch == "6":
            volunteer_report()

        elif ch == "7":
            overall_report()

        elif ch == "8":
            save_all()

        elif ch == "9":
            break

        else:
            print("Invalid choice")



# MAIN PROGRAM


load_all()

while True:
    print("\n========== DonateWise ==========")
    print("1. Donor and Campaign Management")
    print("2. Monetary Donation")
    print("3. Item Donation")
    print("4. Show Inventory")
    print("5. Beneficiary Request")
    print("6. Resource Distribution")
    print("7. Assign Volunteer")
    print("8. Campaign Progress")
    print("9. Donation Acknowledgement")
    print("10. Campaign Analytics")
    print("11. Reports and Data Management")
    print("12. Save and Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        management_menu()

    elif choice == "2":
        money_donation()

    elif choice == "3":
        item_donation()

    elif choice == "4":
        show_inventory()

    elif choice == "5":
        add_request()

    elif choice == "6":
        distribute()

    elif choice == "7":
        assign_volunteer()

    elif choice == "8":
        campaign_progress()

    elif choice == "9":
        acknowledgement()

    elif choice == "10":
        analytics_menu()

    elif choice == "11":
        report_menu()

    elif choice == "12":
        save_all()
        print("Thank you for using DonateWise!")
        break

    else:
        print("Invalid choice")
