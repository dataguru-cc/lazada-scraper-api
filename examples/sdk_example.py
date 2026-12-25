"""Lazada scraper API: DataGuru Python SDK example.

Runs DataGuru's Lazada APIs and prints the JSON they return:
  - Lazada Product Details: $0.0032 per successful request ($3.20 per 1,000)
  - Lazada Product Search: $0.129 per successful request ($129.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py lazada-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def lazada_product_details(dg):
    """Lazada Product Details: Get product details from a Lazada product URL, including price, discount, ratings, purchase options, specifications, images, seller and delivery information."""
    return dg.call(
        "lazada-product-details",
        product_url="https://www.lazada.sg/products/pdp-i3302822313.html",
    )


def lazada_product_search(dg):
    """Lazada Product Search: Search Lazada in Singapore, Malaysia, the Philippines, Thailand, Vietnam or Indonesia by keyword and get matching products with titles, prices, discounts, ratings, units sold, images and sellers."""
    return dg.call(
        "lazada-product-search",
        query="xiaomi band",
    )


EXAMPLES = {
    "lazada-product-details": lazada_product_details,
    "lazada-product-search": lazada_product_search,
}
DEFAULT = ['lazada-product-details', 'lazada-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
