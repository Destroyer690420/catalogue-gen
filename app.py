"""
PDF Catalogue Generator for Fiberglass Planters
Minimal, keyboard-friendly UI for corporate efficiency.
"""

import streamlit as st
from fpdf import FPDF
import tempfile
import os
from PIL import Image
import io

# Page Configuration - Centered layout for minimal scrolling
st.set_page_config(
    page_title="NEW FIBRE INDIA - Catalogue Generator",
    page_icon="🌿",
    layout="centered"
)

# Minimal Corporate CSS
st.markdown("""
<style>
    /* Remove padding for compact view */
    .main .block-container {
        padding: 1rem 2rem;
        max-width: 900px;
    }
    
    /* Compact header */
    .header {
        background: #1a472a;
        color: white;
        padding: 0.75rem 1.5rem;
        border-radius: 6px;
        margin-bottom: 1rem;
        text-align: center;
    }
    .header h1 { margin: 0; font-size: 1.4rem; font-weight: 600; }
    
    /* Form styling */
    .stTextInput > div > div > input {
        padding: 0.4rem 0.6rem;
        font-size: 0.9rem;
    }
    
    /* Compact buttons */
    .stButton > button {
        padding: 0.4rem 1rem;
        font-size: 0.85rem;
        border-radius: 4px;
    }
    
    /* Product list compact */
    .product-row {
        background: #f8f9fa;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        padding: 0.5rem 1rem;
        margin: 0.25rem 0;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    
    /* Size badge */
    .size-badge {
        background: #e8f5e9;
        border: 1px solid #a5d6a7;
        border-radius: 4px;
        padding: 0.2rem 0.5rem;
        font-size: 0.8rem;
        display: inline-block;
        margin: 0.1rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu, footer, header {visibility: hidden;}
    
    /* Keyboard focus styling */
    input:focus, button:focus {
        outline: 2px solid #1a472a !important;
        outline-offset: 2px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'products' not in st.session_state:
    st.session_state.products = []
if 'current_sizes' not in st.session_state:
    st.session_state.current_sizes = []

# Fixed Contact Details
CONTACT_PHONE = "+91 9555213827"
CONTACT_EMAIL = "newfibreindia1@gmail.com"

# PDF Class
class CataloguePDF(FPDF):
    def __init__(self):
        super().__init__()
    
    def header(self):
        self.set_font('Arial', 'B', 24)
        self.set_text_color(45, 80, 22)
        self.cell(0, 15, 'NEW FIBRE INDIA', 0, 1, 'C')
        self.set_draw_color(74, 124, 35)
        self.set_line_width(0.5)
        self.line(20, 25, 190, 25)
        self.ln(10)
    
    def footer(self):
        self.set_y(-25)
        self.set_draw_color(200, 200, 200)
        self.set_line_width(0.3)
        self.line(20, self.get_y(), 190, self.get_y())
        self.ln(3)
        self.set_font('Arial', 'I', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 6, f'Phone: {CONTACT_PHONE}  |  Email: {CONTACT_EMAIL}', 0, 0, 'C')

def generate_pdf(products):
    pdf = CataloguePDF()
    pdf.set_auto_page_break(auto=True, margin=30)
    
    for product in products:
        pdf.add_page()
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
            img = Image.open(io.BytesIO(product['image_data']))
            if img.mode in ('RGBA', 'P'):
                img = img.convert('RGB')
            img.save(tmp_file.name, 'PNG')
            tmp_path = tmp_file.name
        
        try:
            img_width = 100
            x_pos = (210 - img_width) / 2
            pdf.image(tmp_path, x=x_pos, y=40, w=img_width)
            
            pdf.set_y(130)
            pdf.set_font('Arial', 'B', 20)
            pdf.set_text_color(45, 80, 22)
            pdf.cell(0, 12, product['name'], 0, 1, 'C')
            
            pdf.set_draw_color(74, 124, 35)
            pdf.set_line_width(0.8)
            pdf.line(70, pdf.get_y() + 2, 140, pdf.get_y() + 2)
            pdf.ln(10)
            
            table_width = 140
            table_x = (210 - table_width) / 2
            col_size_width = 90
            col_price_width = 50
            row_height = 10
            
            pdf.set_x(table_x)
            pdf.set_font('Arial', 'B', 12)
            pdf.set_fill_color(45, 80, 22)
            pdf.set_text_color(255, 255, 255)
            pdf.cell(col_size_width, row_height, 'SIZE / DIMENSIONS', 1, 0, 'C', True)
            pdf.cell(col_price_width, row_height, 'PRICE', 1, 1, 'C', True)
            
            pdf.set_font('Arial', '', 11)
            pdf.set_text_color(50, 50, 50)
            
            for i, size_entry in enumerate(product['sizes']):
                if i % 2 == 0:
                    pdf.set_fill_color(245, 250, 245)
                else:
                    pdf.set_fill_color(255, 255, 255)
                
                pdf.set_x(table_x)
                pdf.cell(col_size_width, row_height, size_entry['size'], 1, 0, 'C', True)
                pdf.set_font('Arial', 'B', 11)
                pdf.set_text_color(74, 124, 35)
                pdf.cell(col_price_width, row_height, size_entry['price'], 1, 1, 'C', True)
                pdf.set_font('Arial', '', 11)
                pdf.set_text_color(50, 50, 50)
        finally:
            os.unlink(tmp_path)
    
    return pdf.output(dest='S').encode('latin-1')

# Header
st.markdown('<div class="header"><h1>🌿 NEW FIBRE INDIA - Catalogue Generator</h1></div>', unsafe_allow_html=True)



# Main form in columns - all inputs visible without scrolling
c1, c2, c3 = st.columns([2, 2, 2])

with c1:
    st.markdown("**📷 Image**")
    uploaded_image = st.file_uploader("Image", type=['jpg', 'jpeg', 'png'], label_visibility="collapsed")

with c2:
    st.markdown("**📦 Product Name**")
    product_name = st.text_input("Name", placeholder="e.g., ARMONIA", label_visibility="collapsed")
    
    st.markdown("**📐 Size**")
    new_size = st.text_input("Size", placeholder="48x48 cm", label_visibility="collapsed", key="size_input")

with c3:
    st.markdown("**💰 Price**")
    new_price = st.text_input("Price", placeholder="₹2,500", label_visibility="collapsed", key="price_input")
    
    # Add size button
    if st.button("➕ Add Size", use_container_width=True):
        if new_size and new_price:
            st.session_state.current_sizes.append({'size': new_size, 'price': new_price})
            st.rerun()

# Show current sizes inline
if st.session_state.current_sizes:
    sizes_html = " ".join([f"<span class='size-badge'>{s['size']} → {s['price']}</span>" for s in st.session_state.current_sizes])
    st.markdown(f"**Sizes:** {sizes_html}", unsafe_allow_html=True)

# Action buttons row
st.markdown("---")
b1, b2, b3, b4 = st.columns(4)

with b1:
    if st.button("✅ Add Product", type="primary", use_container_width=True):
        if uploaded_image and product_name and st.session_state.current_sizes:
            st.session_state.products.append({
                'name': product_name,
                'sizes': st.session_state.current_sizes.copy(),
                'image_data': uploaded_image.getvalue(),
                'image_name': uploaded_image.name
            })
            st.session_state.current_sizes = []
            st.rerun()
        else:
            st.toast("⚠️ Need image, name & at least 1 size!")

with b2:
    if st.session_state.products:
        pdf_data = generate_pdf(st.session_state.products)
        st.download_button("📥 Download PDF", pdf_data, "catalogue.pdf", "application/pdf", use_container_width=True)
    else:
        st.button("📥 Download PDF", disabled=True, use_container_width=True)

with b3:
    if st.button("🔄 Clear Sizes", use_container_width=True):
        st.session_state.current_sizes = []
        st.rerun()

with b4:
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.products = []
        st.session_state.current_sizes = []
        st.rerun()

# Compact product list
st.markdown(f"### Products ({len(st.session_state.products)})")

if st.session_state.products:
    for idx, product in enumerate(st.session_state.products):
        cols = st.columns([1, 4, 1])
        with cols[0]:
            img = Image.open(io.BytesIO(product['image_data']))
            st.image(img, width=50)
        with cols[1]:
            sizes_str = ", ".join([f"{s['size']}:{s['price']}" for s in product['sizes']])
            st.markdown(f"**{product['name']}** — {sizes_str}")
        with cols[2]:
            if st.button("❌", key=f"del_{idx}"):
                st.session_state.products.pop(idx)
                st.rerun()
else:
    st.caption("No products yet. Add your first product above.")
