import os, requests, streamlit as st

st.set_page_config(page_title="Home - Most Bought", page_icon="🛒", layout="centered")
CART_API_BASE = os.getenv("CART_API_BASE", "http://cart:5001")

CATALOG = [
    {"id": "p1", "name": "Wireless Mouse", "price": 19.99},
    {"id": "p2", "name": "USB-C Cable", "price": 9.49},
    {"id": "p3", "name": "Notebook", "price": 4.99},
    {"id": "p4", "name": "Water Bottle", "price": 12.00},
]

st.title("🏬 Home — Most Bought Items")

# show quick cart count (best-effort)
cart_count = 0
try:
    r = requests.get(f"{CART_API_BASE}/items", timeout=3)
    if r.ok:
        cart_count = sum(item.get("qty", 1) for item in r.json().get("items", []))
except Exception:
    pass

st.caption(f"Cart items: **{cart_count}**  •  Visit `/cart`")
st.divider()

for product in CATALOG:
    with st.container(border=True):
        left, right = st.columns([3,1])
        with left:
            st.subheader(product["name"])
            st.write(f"${product['price']:.2f}")
        with right:
            if st.button("Add to cart", key=f"add-{product['id']}"):
                try:
                    resp = requests.post(
                        f"{CART_API_BASE}/add",
                        json={"id": product["id"], "name": product["name"], "price": product["price"], "qty": 1},
                        timeout=3
                    )
                    st.success("Added!" if resp.ok else f"Add failed: {resp.status_code}")
                except Exception as e:
                    st.error(f"Cart API unreachable: {e}")
