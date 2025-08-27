import statistics

times_path = "docs/llm/times.md"

with open(times_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

times = []
# Find first data line (after the line starting with |--------)
header_found = False
for line in lines:
    if not header_found:
        if line.strip().startswith("|--------"):
            header_found = True
        continue
    # Skip possible separator lines or empty lines
    if not line.strip() or line.strip().startswith("|--------"):
        continue
    parts = line.strip().split("|")
    if len(parts) < 4:
        continue
    model = parts[1].strip()
    file_name = parts[2].strip()
    try:
        duration = float(parts[3].strip())
        times.append((model, file_name, duration))
    except ValueError:
        continue

# Calculate average and median times for each model
average_times = {}
for model, file_name, duration in times:
    if model not in average_times:
        average_times[model] = []
    average_times[model].append(duration)

# Output average and median times for each model, sorted alphabetically
print("\nZusammenfassung:")
print("| Modell | Durchschnitt (Sekunden) | Median (Sekunden) | Min | Max |")
print("|--------|------------------------|-------------------|-----|-----|")
for model in sorted(average_times.keys()):
    durations = average_times[model]
    avg_duration = sum(durations) / len(durations)
    median_duration = statistics.median(durations)
    min_duration = min(durations)
    max_duration = max(durations)
    print(f"| {model} | {avg_duration:.2f} | {median_duration:.2f} | {min_duration:.2f} | {max_duration:.2f} |")

print("Zeiten:")
print("Llama3.1: [", end="")
switch=0
ctr=0
for model, file_name, duration in times:
    if model == "qwen3:8b" and switch == 0:
        print("]")
        print("Qwen3: [", end="")
        switch += 1
    ctr += 1
    if ctr == 16 or ctr == 32:
        print(duration, end="")
    else: 
        print(duration, end=", ")
print("]")