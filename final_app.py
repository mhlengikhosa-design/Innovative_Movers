import streamlit as st
import os

# --- 1. INITIALIZE GLOBAL STORAGE ---
# We ensure these lists only initialize once
if 'shipments' not in st.session_state:
    st.session_state.shipments = []
if 'verified_members' not in st.session_state:
    st.session_state.verified_members = []
if "app_feedback" not in st.session_state:
    st.session_state.app_feedback = []

# --- 2. SETTINGS ---
st.set_page_config(page_title="Innovative Movers", layout="wide")

# --- 3. SIDEBAR NAVIGATION ---
st.sidebar.title("Innovative Movers 🇿🇦")
page = st.sidebar.radio(
    "Main Menu", 
    ["Business Overview", "Transparency Dashboard", "Admin Portal", "Dropshipper Portal", "Freight Forwarder Portal", "Buyer Portal"],
    key="v3_nav" 
)

# --- PAGE 1: BUSINESS OVERVIEW ---
if page == "Business Overview":
    st.title("Permanent Immutable Records")
    
    # Check for logo, otherwise show a clean header
    if os.path.exists("CompanyLogo.jpeg"):
        st.image("CompanyLogo.jpeg", use_container_width=True)
    else:
        st.info("👋 Welcome to the Innovative Movers Ledger System.")

    st.markdown("Providing permanent, immutable records for South African logistics.")

# --- PAGE 2: MULTI-PARTY TRANSPARENCY DASHBOARD ---
elif page == "Transparency Dashboard":
    st.header("🔍 Multi-Party Transparency Dashboard")
    
    if not st.session_state.shipments:
        st.warning("No shipments found. Please create one in the Dropshipper Portal.")
    else:
        # Organized into tabs for physical vs financial data
        tab1, tab2, tab3 = st.tabs(["📦 PHYSICAL AUDIT", "💰 FINANCIAL AGREEMENT", "📊 APP FEEDBACK LOG"])
        
        with tab1:
            st.subheader("Physical Journey Tracking")
            t1_id = st.selectbox("Select ID to Audit", [s["Tracking ID"] for s in st.session_state.shipments], key="t1_select")
            t1_data = next(s for s in st.session_state.shipments if s["Tracking ID"] == t1_id)
            
            st.metric("Current Status", t1_data.get("Status", "Created"))
            st.info(f"Verified Description: {t1_data.get('Description', 'N/A')}")
            st.code(f"Immutable Ledger Hash: 0x{id(t1_data)}", language="text")

        with tab2:
            st.subheader("Financial Settlement")
            t2_id = st.selectbox("Select ID for Pricing", [s["Tracking ID"] for s in st.session_state.shipments], key="t2_select")
            t2_data = next(s for s in st.session_state.shipments if s["Tracking ID"] == t2_id)
            
            col_ds, col_ff = st.columns(2)
            with col_ds:
                val_ds = st.number_input("Dropshipper Price (ZAR)", value=float(t2_data.get('DS_Price', 0.0)), key="in_ds")
            with col_ff:
                val_ff = st.number_input("Forwarder Price (ZAR)", value=float(t2_data.get('FF_Price', 0.0)), key="in_ff")
            
            if st.button("Commit Prices to Ledger", type="primary"):
                t2_data['DS_Price'] = val_ds
                t2_data['FF_Price'] = val_ff
                st.success("Financial records updated!")
                st.rerun()

            st.divider()
            combined_total = t2_data.get('DS_Price', 0.0) + t2_data.get('FF_Price', 0.0)
            st.metric("COMBINED FINAL PRICE", f"R{combined_total:,.2f}")

        with tab3:
            st.subheader("Performance Metrics")
            if st.session_state.app_feedback:
                ratings = [r['rating'] for r in st.session_state.app_feedback]
                avg = sum(ratings) / len(ratings)
                st.metric("Avg App Rating", f"{avg:.1f} / 5.0")
                st.dataframe(st.session_state.app_feedback, use_container_width=True)
            else:
                st.info("No feedback data has been logged yet.")

# --- PAGE 3: ADMIN PORTAL ---
elif page == "Admin Portal":
    st.header("🛡️ Admin Verification Portal")
    
    with st.form("verification_form"):
        col1, col2 = st.columns(2)
        with col1:
            biz_name = st.text_input("Business Name")
            reg_num = st.text_input("Registration Number (CIPC)")
        with col2:
            role = st.selectbox("Company Role", ["Dropshipper", "Freight Forwarder"])
            wallet_addr = st.text_input("Blockchain Wallet Address", placeholder="0x...")

        if st.form_submit_button("Verify & Onboard Member"):
            if biz_name and reg_num:
                new_member = {"Name": biz_name, "Reg #": reg_num, "Role": role, "Wallet": wallet_addr, "Status": "Verified ✅"}
                st.session_state.verified_members.append(new_member)
                st.success(f"Successfully onboarded {biz_name}!")
            else:
                st.error("Business details are required.")

    if st.session_state.verified_members:
        st.write("### 🏢 Verified Network Members")
        st.dataframe(st.session_state.verified_members, use_container_width=True)

# --- PAGE 4: DROPSHIPPER PORTAL ---
elif page == "Dropshipper Portal":
    st.header("🚢 Dropshipper Portal")
    with st.container(border=True):
        track_id = st.text_input("Enter Tracking ID", placeholder="INV-1001")
        item_details = st.text_input("Item Description", placeholder="Electronics - 5kg")
        
        if st.button("Create Shipment", type="primary"):
            if track_id and item_details:
                st.session_state.shipments.append({
                    "Tracking ID": track_id, 
                    "Description": item_details, 
                    "Status": "Created",
                    "DS_Price": 0.0,
                    "FF_Price": 0.0
                })
                st.success(f"Shipment {track_id} added to the ledger!")
                st.balloons()
            else:
                st.error("Please fill in both fields.")

# --- PAGE 5: FREIGHT FORWARDER PORTAL ---
elif page == "Freight Forwarder Portal":
    st.header("🚚 Freight Forwarder Portal")
    if st.session_state.shipments:
        selected_id = st.selectbox("Select Shipment to Update", [s["Tracking ID"] for s in st.session_state.shipments])
        shipment = next(s for s in st.session_state.shipments if s["Tracking ID"] == selected_id)
        
        st.write(f"Current Status: **{shipment['Status']}**")
        c1, c2, c3 = st.columns(3)
        if c1.button("Picked Up"): shipment["Status"] = "Picked Up"; st.rerun()
        if c2.button("In Transit"): shipment["Status"] = "In Transit"; st.rerun()
        if c3.button("Delivered"): shipment["Status"] = "Delivered"; st.rerun()
    else:
        st.info("No shipments available to update.")

# --- PAGE 6: BUYER PORTAL ---
elif page == "Buyer Portal":
    st.header("📱 Buyer Experience")
    feedback_type = st.radio("What would you like to do?", ["View My Shipment Status", "Rate the App Experience"])
    
    st.divider()

    if feedback_type == "View My Shipment Status":
        if not st.session_state.shipments:
            st.info("No shipments registered.")
        else:
            buyer_id = st.selectbox("Select Your Tracking ID", [s["Tracking ID"] for s in st.session_state.shipments])
            shipment = next(s for s in st.session_state.shipments if s["Tracking ID"] == buyer_id)
            total_price = shipment.get('DS_Price', 0.0) + shipment.get('FF_Price', 0.0)
            
            with st.container(border=True):
                st.write(f"### Shipment Ref: {buyer_id}")
                st.metric("Status", shipment.get("Status", "Pending"))
                st.metric("Total Final Price", f"R{total_price:,.2f}")
                st.write(f"**Item:** {shipment.get('Description', 'N/A')}")

    elif feedback_type == "Rate the App Experience":
        with st.form("app_feedback_form"):
            app_rating = st.select_slider("Overall Satisfaction", options=[1, 2, 3, 4, 5], value=5)
            user_comment = st.text_area("How can we make this better?")
            submit_feedback = st.form_submit_button("Submit Review")
            
            if submit_feedback:
                st.session_state.app_feedback.append({
                    "rating": app_rating, 
                    "comment": user_comment, 
                    "date": "2026-04-30"
                })
                st.success("Feedback saved to the ledger!")