log_file_name = "atm_simulator.log"

try:
    log_file = open(log_file_name, "r")
except:
    print("The file", log_file_name, "does not exist.")
else:

    print("DATE/TIME                DESCRIPTION              DATA")
    print("--------------------------------------------------------")

    for line in log_file:
        line = line.strip()
        parts = line.split("::")

        if len(parts) == 3:
            date_time = parts[0]
            description = parts[1]
            data = parts[2]

            print(date_time, description, data)

    log_file.close()