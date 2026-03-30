
alerts = []

with open('../logs/ics_network.log') as f:
    for line in f:
        if "ANOMALY" in line:
            alerts.append(line.strip())

with open('../reports/alerts.txt', 'w') as f:
    for a in alerts:
        f.write(a + "\n")

print(f"Detected {len(alerts)} anomalies.")
