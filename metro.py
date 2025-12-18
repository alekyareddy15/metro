import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64
def generate_qr(data):
    qr=qrcode.QRCode(version=1,box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img=qr.make_image(fill_color ="black", black_color="white")
    return img
st.set_page_config(page_title="Metro Ticket Booking",page_icon="@")
st.title("@Metro ticket Booking sytem with qr code+Auto voice")
station=["ammerpet","miyapur","LB Nagar","KBHP","JNTU"]
name=st.text_input("passanger Name")
source=st.selectbox("Source Station",station)
destination=st.selectbox("destination station",station)
no_tickets=st.number_input("no of tickets",min_value=1,value=1)
price_per_ticket=30
total_amount=no_tickets*price_per_ticket
st.info(f"Total amount:${total_amount}")
if st.button("BOOK TICKET"):
   if name.strip()=="":
        st.error("please enter passanger name")
   elif source ==destination:
        st.error("source and destination cannot be same.please re enter")
   else:
            booking_id=str(uuid.uuid4())[:8]
            qr_data=(
                f"BookingID:{booking_id}\n"
                f"Name:{name}\nFrom:{source}\nTo: {destination}\nTickets:{no_tickets}")
            qr_img=generate_qr(qr_data)
            buf =BytesIO()
            qr_img.save(buf,format="PNG")
            qr_bytes=buf.getvalue()
            st.success("Ticket BOOKED SUCCESSFULLY")
            st.write("ticket details")
            st.write(f"**BookingID:**{booking_id}")
            st.write(f"**passanger:**{name}")
            st.write(f"**from:**{source}")
            st.write(f"**To:**{destination}")
            st.write(f"**tickets:**{no_tickets}")
            st.write(f"**amount paid:**$(total_amount)")
            st.image(qr_bytes,width=250)
