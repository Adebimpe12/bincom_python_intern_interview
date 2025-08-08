from collections import defaultdict
from bs4 import BeautifulSoup
import random
import psycopg2
from collections import Counter
import statistics

html_path = r"C:\Users\atade\python_dev_intern_interview\python_class_question.html"

with open(html_path, encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

day_colours = defaultdict(list)

# Iterate through all rows, skip non-data rows
for row in soup.find_all("tr"):
    tds = row.find_all("td")
    if len(tds) < 2:
        continue

    day = tds[0].get_text(strip=True).upper()
    colours = [c.strip().upper() for c in tds[1].get_text().split(",") if c.strip()]

    # Append all colours 
    day_colours[day].extend(colours)

# Correct typos
for day, colours in day_colours.items():
    day_colours[day] = [c.replace("BLEW", "BLUE").replace("ARSH", "ASH") for c in colours]

# Convert to normal dict
day_colours = dict(day_colours)

for day, colours in day_colours.items():
    print(f"{day}: {colours}")

# Flatten list
all_colours = [colour for colours in day_colours.values() for colour in colours]

#Count colours
colour_counts = Counter(all_colours)
frequencies = list(colour_counts.values())

# 1. Mean colour
mean_freq = statistics.mean(frequencies)
mean_colour = [colour for colour, count in colour_counts.items() if count == round(mean_freq)]

# 2. Most worn colour
most_common_colour, most_common_count = colour_counts.most_common(1)[0]

# 3. Median colour
median_freq = statistics.median(frequencies)
median_colour = [colour for colour, count in colour_counts.items() if count == median_freq]

# 4. Variance
variance_colours = statistics.pvariance(frequencies)

# 5. Probability of red
prob_red = colour_counts["RED"] / len(all_colours)



import psycopg2

try:
    conn = psycopg2.connect(
        dbname="bincom_db",
        user="postgres",
        password="Adebimpe",
        host="localhost",
        port="5432"
    )
    print("Connected successfully!")
    conn.close()
except Exception as e:
    print("Connection failed:", e)

# 6. Save to Postgres
def save_to_postgres():
    try:
        conn = psycopg2.connect(
            dbname="bincom_db",
            user="postgres",
            password="Adebimpe",
            host="localhost",
            port="5432"
        )
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS colours (colour VARCHAR(20), frequency INT);")
        cur.execute("DELETE FROM colours;")  # Clear old data
        for colour, freq in colour_counts.items():
            cur.execute("INSERT INTO colours (colour, frequency) VALUES (%s, %s)", (colour, freq))
        conn.commit()
        cur.close()
        conn.close()
        print("Data saved to PostgreSQL successfully.")
    except Exception as e:
        print("PostgreSQL connection failed:", e)
save_to_postgres()

# 7. Recursive search
def recursive_search(lst, target, index=0):
    if index >= len(lst):
        return False
    if lst[index] == target:
        return True
    return recursive_search(lst, target, index + 1)

# 8. Binary sequence "3 ones → 1 else 0"
def transform_binary_sequence(seq):
    seq_list = list(seq)
    output = ['0'] * len(seq_list)
    for i in range(len(seq_list) - 2):
        if seq_list[i] == '1' and seq_list[i+1] == '1' and seq_list[i+2] == '1':
            output[i+2] = '1'
    return "".join(output)

input_seq = "0101101011101011011101101000111"
output_seq = transform_binary_sequence(input_seq)

# 9. Sum first 50 Fibonacci numbers
def fibonacci_sum(n):
    a, b = 0, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total

fib_sum_50 = fibonacci_sum(50)

# 10. Random 4-digit binary to decimal 
binary_str = "".join(str(random.randint(0, 1)) for _ in range(4))
decimal_value = int(binary_str, 2)

print("Mean colour:", mean_colour)
print("Most worn colour:", most_common_colour)
print("Median colour:", median_colour)
print("Variance of colours:", variance_colours)
print("Probability of red:", prob_red)
print("Random binary:", binary_str, "Decimal:", decimal_value)
print("Sum of first 50 Fibonacci numbers:", fib_sum_50)
print("Recursive search (find 5 in list):", recursive_search([1, 3, 5, 7], 5))
print("Binary transformation output:", output_seq)


