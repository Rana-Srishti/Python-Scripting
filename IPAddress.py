import pandas as pd

# Read Excel file
df = pd.read_excel("ip_logs.xlsx")

# Set threshold
THRESHOLD = 3

# Count IP occurrences
ip_count = {}

for ip in df["Source IP"]:
    ip_count[ip] = ip_count.get(ip, 0) + 1

# Create summary data
summary_data = []

for ip, count in ip_count.items():

    if count > THRESHOLD:
        status = "SUS"
    else:
        status = "Normal"

    summary_data.append([ip, count, status])

# Create output dataframe
output_df = pd.DataFrame(
    summary_data,
    columns=["Source IP", "Count", "Status"]
)

# Save output file
output_df.to_excel("ip_summary.xlsx", index=False)

print("Analysis Complete!")
print("Results saved to ip_summary.xlsx")

# Print suspicious IPs
print("\nSuspicious IPs:")

for ip, count in ip_count.items():
    if count > THRESHOLD:
        print(f"{ip} --> {count} requests")

data = pd.read_excel('ip_summary.xlsx')
print(data)