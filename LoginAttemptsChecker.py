import pandas as pd

df = pd.read_excel("login_attempts.xlsx")


failed_logins = df[df["Login Status"] == "Failed"]


failure_count = failed_logins.groupby("Email ID").size()

for email, count in failure_count.items():
    print(f"{email}: {count} failed attempts")
    if count > 3:
        print(f"{email} : {count} Failed attempts. They are sus.")