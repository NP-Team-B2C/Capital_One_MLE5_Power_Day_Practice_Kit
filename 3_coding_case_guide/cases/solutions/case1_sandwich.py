"""
Case 1 - Sammy's Sandwich Shop: the "$5 for a 12-inch" promotion
-----------------------------------------------------------------
Numbers for the base case come from Capital One's published practice case.
The coding steps, the capacity data and the twists are added for practice.
Standard library only, so it runs in any interview editor.
"""

# One row per item on the menu. "mix" = share of sandwiches sold today.
MENU = [
    {"meat": "turkey",     "bread": "white", "price": 6.00, "mix": 0.20},
    {"meat": "turkey",     "bread": "wheat", "price": 6.00, "mix": 0.40},
    {"meat": "roast_beef", "bread": "white", "price": 7.50, "mix": 0.20},
    {"meat": "roast_beef", "bread": "wheat", "price": 7.50, "mix": 0.20},
]
# Variable (ingredient) cost per sandwich, by component
INGREDIENT_COST = {"white": 3.00, "wheat": 2.00, "turkey": 1.00, "roast_beef": 3.00}

WEEKLY_VOLUME = 1_000          # sandwiches per week today (revealed when asked)
PROMO_PRICE = 5.00


def weighted_average(values, weights):
    """sum(value * weight) / sum(weights). Works even if weights don't sum to 1."""
    if len(values) != len(weights):
        raise ValueError("values and weights must have the same length")
    total_weight = sum(weights)
    if total_weight <= 0:
        raise ValueError("weights must add up to a positive number")
    return sum(v * w for v, w in zip(values, weights)) / total_weight


def unit_cost(item, costs):
    """Ingredient cost of one sandwich = meat + bread."""
    return costs[item["meat"]] + costs[item["bread"]]


def item_price(item, promo_price=None, promo_meats=None):
    """Price the customer pays. promo_meats=None means 'promo applies to all'."""
    on_promo = promo_price is not None and (
        promo_meats is None or item["meat"] in promo_meats)
    return promo_price if on_promo else item["price"]


def unit_economics(menu, costs, promo_price=None, promo_meats=None):
    """Average price, cost and profit per sandwich, weighted by the sales mix."""
    weights = [item["mix"] for item in menu]
    prices = [item_price(item, promo_price, promo_meats) for item in menu]
    unit_costs = [unit_cost(item, costs) for item in menu]
    avg_price = weighted_average(prices, weights)
    avg_cost = weighted_average(unit_costs, weights)
    return {"avg_price": avg_price, "avg_cost": avg_cost,
            "avg_profit": avg_price - avg_cost}


def breakeven_multiplier(profit_per_unit_now, profit_per_unit_new):
    """How many times today's volume keeps total profit unchanged."""
    if profit_per_unit_new <= 0:
        return float("inf")   # we lose money on every unit: no volume can fix it
    return profit_per_unit_now / profit_per_unit_new


def volumes_from_mix(menu, total_volume):
    """Turn shares into sandwich counts per item, keyed by (meat, bread)."""
    return {(i["meat"], i["bread"]): i["mix"] * total_volume for i in menu}


def weekly_profit(volumes, menu, costs, promo_price=None, promo_meats=None):
    """Total profit for a given number of sandwiches of each item."""
    total = 0.0
    for item in menu:
        key = (item["meat"], item["bread"])
        margin = item_price(item, promo_price, promo_meats) - unit_cost(item, costs)
        total += volumes.get(key, 0) * margin
    return total


def required_new_turkey(menu, costs, base_volumes, switch_rate=0.0,
                        promo_price=PROMO_PRICE):
    """Turkey-only promo. Roast-beef buyers may switch to turkey (switch_rate),
    keeping their bread choice. New customers buy turkey in today's bread split.
    Returns (new turkey sandwiches needed, total weekly volume at break-even)."""
    target = weekly_profit(base_volumes, menu, costs)          # profit to protect

    vols = dict(base_volumes)                                   # copy, don't mutate
    for bread in ("white", "wheat"):
        moved = base_volumes[("roast_beef", bread)] * switch_rate
        vols[("roast_beef", bread)] -= moved
        vols[("turkey", bread)] += moved

    profit_now = weekly_profit(vols, menu, costs, promo_price, {"turkey"})

    # Profit from one NEW turkey customer, using today's turkey bread split
    turkey = [i for i in menu if i["meat"] == "turkey"]
    new_margin = weighted_average(
        [item_price(i, promo_price, {"turkey"}) - unit_cost(i, costs) for i in turkey],
        [i["mix"] for i in turkey])

    extra_needed = max(0.0, (target - profit_now) / new_margin)
    return extra_needed, sum(vols.values()) + extra_needed


KITCHEN_CAPACITY = 1_800     # sandwiches/week with today's staff (revealed later)
EXTRA_SHIFT_COST = 1_200     # $/week per extra shift
EXTRA_SHIFT_CAPACITY = 1_000 # sandwiches/week each extra shift adds


def labour_cost_for(volume):
    """Extra weekly labour needed above today's capacity (step cost)."""
    if volume <= KITCHEN_CAPACITY:
        return 0.0
    shortfall = volume - KITCHEN_CAPACITY
    shifts = -(-shortfall // EXTRA_SHIFT_CAPACITY)    # ceiling division
    return shifts * EXTRA_SHIFT_COST


def net_weekly_profit(volume, profit_per_unit):
    # round to cents: 0.80 is stored as 0.7999999..., so tidy the float noise
    return round(volume * profit_per_unit - labour_cost_for(volume), 2) + 0.0


def breakeven_with_capacity(profit_per_unit, target, max_volume=10_000, step=10):
    """Smallest weekly volume whose net profit reaches the target, else None."""
    for volume in range(0, max_volume + 1, step):
        if net_weekly_profit(volume, profit_per_unit) >= target:
            return volume
    return None


def avg_profit_per_sandwich_BUGGY(menu, costs, promo_price=None):
    total_profit = 0
    for item in menu:
        price = promo_price or item["price"]
        cost = costs[item["meat"]] + costs[item["meat"]]
        total_profit += price - cost
    return total_profit / len(menu)


def avg_profit_per_sandwich(menu, costs, promo_price=None):
    weights = [item["mix"] for item in menu]
    if abs(sum(weights) - 1.0) > 0.001:                       # data-quality guard
        print(f"WARNING: mix adds up to {sum(weights):.3f}, not 1.0")
    margins = []
    for item in menu:
        price = item["price"] if promo_price is None else promo_price   # fix 1
        cost = costs[item["meat"]] + costs[item["bread"]]                # fix 2
        margins.append(price - cost)
    return weighted_average(margins, weights)                            # fix 3


def promo_price_sensitivity(menu, costs, prices):
    """Break-even volume multiplier for each candidate promo price."""
    now = unit_economics(menu, costs)["avg_profit"]
    rows = []
    for p in prices:
        new = unit_economics(menu, costs, promo_price=p)["avg_profit"]
        rows.append((p, new, breakeven_multiplier(now, new)))
    return rows


def main():
    print("=== Part 1: today vs. promotion (mix unchanged) ===")
    today = unit_economics(MENU, INGREDIENT_COST)
    promo = unit_economics(MENU, INGREDIENT_COST, promo_price=PROMO_PRICE)
    mult = breakeven_multiplier(today["avg_profit"], promo["avg_profit"])
    for name, r in (("Today", today), ("$5 promo", promo)):
        print(f"{name:9} price ${r['avg_price']:.2f}  cost ${r['avg_cost']:.2f}"
              f"  profit ${r['avg_profit']:.2f}")
    print(f"Break-even volume = {mult:.2f}x today "
          f"({mult * WEEKLY_VOLUME:,.0f} sandwiches/week vs {WEEKLY_VOLUME:,})")

    print("\n=== Twist 1: promo limited to turkey (roast beef volume unchanged) ===")
    base = volumes_from_mix(MENU, WEEKLY_VOLUME)
    for rate in (0.0, 0.25):
        extra, total = required_new_turkey(MENU, INGREDIENT_COST, base, rate)
        print(f"switch rate {rate:.0%}: need {extra:,.0f} new turkey sandwiches/week"
              f" -> total {total:,.0f}/week ({total / WEEKLY_VOLUME - 1:+.0%})")

    print("\n=== Twist 2: full promo, but mix shifts to 50/50 turkey/roast beef ===")
    shifted = [dict(item, mix=0.5 * (item["mix"] / 0.6 if item["meat"] == "turkey"
                                     else item["mix"] / 0.4)) for item in MENU]
    promo_shift = unit_economics(shifted, INGREDIENT_COST, promo_price=PROMO_PRICE)
    mult_shift = breakeven_multiplier(today["avg_profit"], promo_shift["avg_profit"])
    print(f"profit/sandwich ${promo_shift['avg_profit']:.2f} -> need {mult_shift:.2f}x volume")

    print("\n=== Twist 3: kitchen capacity (step costs) ===")
    target = today["avg_profit"] * WEEKLY_VOLUME                     # $2,400/week
    for volume in (1_800, 2_800, 3_000, 3_800):
        net = net_weekly_profit(volume, promo["avg_profit"])
        print(f"full promo, {volume:,}/week: margin ${volume * promo['avg_profit']:,.0f}"
              f" - labour ${labour_cost_for(volume):,.0f} = net ${net:,.0f}")
    print("break-even volume incl. labour:",
          breakeven_with_capacity(promo["avg_profit"], target))
    print("turkey-only needs 1,390/week -> extra labour:",
          f"${labour_cost_for(1_390):,.0f}")

    print("\n=== Bug hunt ===")
    print("buggy :", round(avg_profit_per_sandwich_BUGGY(MENU, INGREDIENT_COST), 2))
    print("fixed :", round(avg_profit_per_sandwich(MENU, INGREDIENT_COST), 2))
    print("buggy, promo $0 (edge case):",
          round(avg_profit_per_sandwich_BUGGY(MENU, INGREDIENT_COST, 0.0), 2))
    print("fixed, promo $0 (edge case):",
          round(avg_profit_per_sandwich(MENU, INGREDIENT_COST, 0.0), 2))

    print("\n=== Sensitivity: promo price vs. break-even volume ===")
    for p, new, m in promo_price_sensitivity(MENU, INGREDIENT_COST,
                                             [4.50, 5.00, 5.50, 5.80, 6.00]):
        print(f"promo ${p:.2f}: profit/sandwich ${new:.2f}  break-even {m:.2f}x")


# ---------------------------------------------------------------- self-check
def _run_checks(title, checks):
    print(f"{title} self-check")
    passed = 0
    for name, fn in checks:
        try:
            ok = bool(fn())
            print(f"  {'PASS' if ok else 'FAIL'}  {name}")
            passed += ok
        except NotImplementedError:
            print(f"  TODO  {name}")
        except Exception as exc:                      # show the error, keep going
            print(f"  ERROR {name}: {exc!r}")
    print(f"  {passed}/{len(checks)} checks passed")

def self_check():
    import math
    base = volumes_from_mix(MENU, WEEKLY_VOLUME)
    _run_checks("Case 1", [
        ("weighted average", lambda: math.isclose(weighted_average([6, 7.5], [0.6, 0.4]), 6.6)),
        ("profit per sandwich today = $2.40",
         lambda: math.isclose(unit_economics(MENU, INGREDIENT_COST)["avg_profit"], 2.40)),
        ("profit per sandwich at $5 = $0.80",
         lambda: math.isclose(unit_economics(MENU, INGREDIENT_COST, 5.0)["avg_profit"], 0.80)),
        ("break-even multiplier = 3.0x", lambda: math.isclose(breakeven_multiplier(2.4, 0.8), 3.0)),
        ("loss-making promo -> inf", lambda: breakeven_multiplier(2.4, -0.1) == float("inf")),
        ("weekly profit today = $2,400",
         lambda: math.isclose(weekly_profit(base, MENU, INGREDIENT_COST), 2400)),
        ("turkey-only, no switching: +360 sandwiches",
         lambda: round(required_new_turkey(MENU, INGREDIENT_COST, base, 0.0)[0]) == 360),
        ("turkey-only, 25% switch: +390 sandwiches",
         lambda: round(required_new_turkey(MENU, INGREDIENT_COST, base, 0.25)[0]) == 390),
        ("step labour cost", lambda: (labour_cost_for(1_800), labour_cost_for(2_800),
                                      labour_cost_for(2_801)) == (0, 1_200, 2_400)),
        ("fixed bug-hunt function",
         lambda: math.isclose(avg_profit_per_sandwich(MENU, INGREDIENT_COST), 2.40)
         and math.isclose(avg_profit_per_sandwich(MENU, INGREDIENT_COST, 0.0), -4.20)),
    ])


if __name__ == "__main__":
    import sys
    self_check() if "--check" in sys.argv else main()
