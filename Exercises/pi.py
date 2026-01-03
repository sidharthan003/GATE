from mpmath import mp

# Set precision to 705 digits (a few extra for rounding safety)
mp.dps = 100000000000000000

# Get pi
pi_value = mp.pi

# Convert to string
pi_str = str(pi_value)

# Print π neatly formatted
print("π up to 10000..... digits after the decimal point:\n")
print(pi_str)
