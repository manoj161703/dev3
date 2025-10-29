import os, requests, streamlit as st

st.set_page_config(page_title="Cart", page_icon="🛒", layout="centered")
CART_API_BASE = os.getenv("CART_API_BASE", "http://localhost:5001")

def fetch_items():
    try:
        r = requests.get(f"{CART_API_BASE}/items", timeout=3)
        if r.ok:
            return r.json().get("items", [])
    except Exception as e:
        st.error(f"API unreachable: {e}")
    return []

st.title("🛒 Your Cart")

items = fetch_items()
if not items:
    st.info("Cart is empty. Go to `/` and add something!")
else:
    total = 0.0
    for it in items:
        with st.container(border=True):
            left, right = st.columns([3,1])
            with left:
                st.subheader(it["name"])
                st.caption(f"${it['price']:.2f} x {it['qty']}")
            with right:
                if st.button("−1", key=f"dec-{it['id']}"):
                    requests.post(f"{CART_API_BASE}/remove", json={"id": it["id"], "name": it["name"], "price": it["price"], "qty": 1})
                    st.rerun()
                if st.button("Remove all", key=f"rm-{it['id']}"):
                    requests.post(f"{CART_API_BASE}/remove", json={"id": it["id"], "name": it["name"], "price": it["price"], "qty": it["qty"]})
                    st.rerun()
            total += it["price"] * it["qty"]

    st.markdown(f"### Total: ${total:.2f}")
    if st.button("Clear cart"):
        requests.post(f"{CART_API_BASE}/clear")
        st.rerun()
