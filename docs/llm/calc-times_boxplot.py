import matplotlib.pyplot as plt

# Deine Daten
llama_times = [199.88, 172.4, 259.47, 171.6, 205.99, 264.02, 202.34, 205.37, 303.48, 239.27, 230.49, 197.15, 258.79, 259.09, 291.34, 279.12]
qwen_times = [314.79, 272.79, 299.61, 353.7, 257.43, 274.78, 282.54, 302.52, 305.13, 397.6, 332.52, 255.34, 414.62, 364.23, 345.13, 372.14]

# Boxplot
plt.figure(figsize=(6, 4))
plt.boxplot([llama_times, qwen_times])
plt.xticks([1, 2], ['Llama3.1:8b', 'Qwen3:8b'])
plt.ylabel("Prompt-Verarbeitungszeit (Sekunden)")
plt.title("Prompt-Verarbeitungszeiten der Open-Source-Modelle")
plt.tight_layout()
plt.savefig("prompt_times_boxplot.pdf")
plt.show()

# Liniendiagramm
plt.figure(figsize=(8, 4))
plt.plot(llama_times, marker='o', label='Llama3.1:8b')
plt.plot(qwen_times, marker='s', label='Qwen3:8b')
plt.ylabel("Prompt-Verarbeitungszeit (Sekunden)")
plt.xlabel("Dokument (Index)")
plt.title("Prompt-Verarbeitungszeiten je Dokument")
plt.legend()
plt.tight_layout()
plt.savefig("prompt_times_linechart.pdf")
plt.show()
