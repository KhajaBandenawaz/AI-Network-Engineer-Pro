import streamlit as st
import ipaddress

st.set_page_config(
    page_title="Subnet Calculator",
    page_icon="🌐"
)
st.sidebar.title("🌐 AI Network Engineer")
st.sidebar.markdown("---")

st.title("🌐 IPv4 Subnet Calculator")

ip = st.text_input("Enter IP Address", "192.168.1.10")

cidr = st.number_input(
    "CIDR Prefix",
    min_value=0,
    max_value=32,
    value=24
)

if st.button("Calculate"):

    try:

        network = ipaddress.IPv4Network(f"{ip}/{cidr}", strict=False)

        first_host = network.network_address + 1
        last_host = network.broadcast_address - 1

        wildcard = ".".join(
            str(255 - int(x))
            for x in str(network.netmask).split(".")
        )

        st.success("Calculation Complete")

        st.write("### Results")

        st.write("**Network Address:**", network.network_address)
        st.write("**Broadcast Address:**", network.broadcast_address)
        st.write("**Subnet Mask:**", network.netmask)
        st.write("**Wildcard Mask:**", wildcard)
        st.write("**First Host:**", first_host)
        st.write("**Last Host:**", last_host)
        st.write("**Total Hosts:**", network.num_addresses)

    except Exception:

        st.error("Invalid IP Address")
        st.markdown("---")
st.caption("Developed by Khaja Bandenawaz | AI Network Engineer Pro")