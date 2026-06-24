import pandas as pd
import random

# ---------------------------------
# LOAD DATA
# ---------------------------------

df = pd.read_csv("products.csv")

df["gender"] = df["gender"].astype(str).str.lower()
df["occasion"] = df["occasion"].astype(str).str.lower()
df["category"] = df["category"].astype(str).str.lower()

# ---------------------------------
# CATEGORY DETECTION
# ---------------------------------

TOP_KEYWORDS = [
    "shirt", "tshirt", "top", "blazer",
    "kurta", "sherwani", "suit",
    "dress", "saree", "jacket"
]

BOTTOM_KEYWORDS = [
    "jeans", "trouser", "chino",
    "pant", "short", "skirt",
    "legging"
]

FOOTWEAR_KEYWORDS = [
    "shoe", "sneaker", "loafer",
    "heel", "sandal", "boot",
    "footwear"
]

ACCESSORY_KEYWORDS = [
    "watch", "necklace", "earring",
    "handbag", "clutch", "cap",
    "sunglass", "jewellery"
]

# ---------------------------------
# FIND MATCHING CATEGORY
# ---------------------------------

def find_products(data, keywords):

    matches = pd.DataFrame()

    for word in keywords:

        temp = data[
            data["category"]
            .str.contains(word, case=False, na=False)
        ]

        matches = pd.concat([matches, temp])

    matches = matches.drop_duplicates()

    return matches

# ---------------------------------
# PICK ITEM
# ---------------------------------

def pick_item(products, used_ids):

    if products.empty:
        return None

    available = products[
        ~products.index.isin(used_ids)
    ]

    if available.empty:
        available = products

    item = available.sample(1).iloc[0]

    used_ids.add(item.name)

    return {
        "name": item["name"],
        "brand": item["brand"],
        "price": item["price_inr"],
        "image": item["image"],
        "site": item["site"],
        "url": item["product_url"]
    }

# ---------------------------------
# GENERATE OUTFIT
# ---------------------------------

def generate_outfit(data, used_ids):

    topwear = pick_item(
        find_products(data, TOP_KEYWORDS),
        used_ids
    )

    bottomwear = pick_item(
        find_products(data, BOTTOM_KEYWORDS),
        used_ids
    )

    footwear = pick_item(
        find_products(data, FOOTWEAR_KEYWORDS),
        used_ids
    )

    accessory = pick_item(
        find_products(data, ACCESSORY_KEYWORDS),
        used_ids
    )

    outfit = {
        "topwear": topwear,
        "bottomwear": bottomwear,
        "footwear": footwear,
        "accessory": accessory
    }

    score = 70

    if topwear:
        score += 7

    if bottomwear:
        score += 7

    if footwear:
        score += 7

    if accessory:
        score += 7

    outfit["score"] = min(score, 98)

    return outfit

# ---------------------------------
# MAIN FUNCTION
# ---------------------------------

def recommend_multiple_outfits(gender, occasion):

    filtered = df[
        (df["gender"] == gender.lower()) &
        (df["occasion"] == occasion.lower())
    ]

    if filtered.empty:
        return []

    outfits = []
    used_ids = set()
    seen_signatures = set()

    attempts = 0

    while len(outfits) < 3 and attempts < 30:

        outfit = generate_outfit(
            filtered,
            used_ids
        )

        signature = (
            outfit["topwear"]["name"] if outfit["topwear"] else "",
            outfit["bottomwear"]["name"] if outfit["bottomwear"] else "",
            outfit["footwear"]["name"] if outfit["footwear"] else "",
            outfit["accessory"]["name"] if outfit["accessory"] else ""
        )

        if signature not in seen_signatures:

            seen_signatures.add(signature)
            outfits.append(outfit)

        attempts += 1

    return outfits
# ---------------------------------
# TEST
# ---------------------------------

if __name__ == "__main__":

    looks = recommend_multiple_outfits(
        "women",
        "wedding"
    )

    for i, look in enumerate(
        looks,
        start=1
    ):
        print(f"\nLOOK {i}")
        print(look)