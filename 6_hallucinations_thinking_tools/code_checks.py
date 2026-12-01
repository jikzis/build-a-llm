"""Executed-code checks for step 6 (profit calculation and the three 'easy' questions)."""
from decimal import Decimal as D, ROUND_HALF_UP
import math

# C. Profit calculation, exact decimal arithmetic
bought = 1247
sold = math.floor(bought * D("0.83"))            # rounded down to whole units
returned = math.floor(sold * D("0.07"))          # rounded down
kept = sold - returned
unsold = bought - sold
price = D("64.90") * (1 - D("0.12"))
revenue = kept * price + unsold * D("21.40")
costs = bought * D("38.75") + bought * D("2.85") + D("6730")
profit = (revenue - costs).quantize(D("0.01"), rounding=ROUND_HALF_UP)
print(f"sold={sold} returned={returned} kept={kept} unsold={unsold} price={price}")
print(f"revenue={revenue} costs={costs} profit=EUR {profit}")

# D. The three questions, answered by code
print("larger of 9.11 and 9.9:", max(9.11, 9.9))
print("r's in strawberry:", "strawberry".count("r"))
print("every third character of Ubiquitous:", "Ubiquitous"[::3])
