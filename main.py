import io

import streamlit as st
from barcode import Code128
from barcode.writer import ImageWriter


st.set_page_config(
    page_title="Generator Barcode",
    page_icon="🏷️",
    layout="centered",
)

st.title("Generator Barcode dari String")
st.write(
    "Masukkan kata atau kalimat, lalu tekan tombol **Generate Barcode**. "
    "Saat barcode dipindai, scanner akan menampilkan teks yang dimasukkan."
)

with st.form("barcode_form"):
    input_text = st.text_area(
        "Teks barcode",
        placeholder="Contoh: Pengiriman Barang Nomor INV-2026-001",
        height=120,
        help="Gunakan teks yang ringkas agar barcode tetap mudah dipindai.",
    )
    generate_button = st.form_submit_button(
        "Generate Barcode",
        type="primary",
        use_container_width=True,
    )

if generate_button:
    cleaned_text = input_text.strip()

    if not cleaned_text:
        st.warning("Silakan masukkan kata atau kalimat terlebih dahulu.")
    else:
        try:
            barcode_buffer = io.BytesIO()

            barcode = Code128(
                cleaned_text,
                writer=ImageWriter(),
            )

            barcode.write(
                barcode_buffer,
                options={
                    "format": "PNG",
                    "module_width": 0.25,
                    "module_height": 15.0,
                    "quiet_zone": 6.5,
                    "font_size": 10,
                    "text_distance": 5.0,
                    "write_text": True,
                    "dpi": 300,
                },
            )

            barcode_png = barcode_buffer.getvalue()

            st.success("Barcode berhasil dibuat.")
            st.image(
                barcode_png,
                caption=f"Isi barcode: {cleaned_text}",
                use_container_width=True,
            )

            st.download_button(
                label="Download Barcode PNG",
                data=barcode_png,
                file_name="barcode.png",
                mime="image/png",
                use_container_width=True,
            )

            st.info(
                "Catatan: semakin panjang teks, semakin lebar dan padat barcode yang dihasilkan. "
                "Untuk hasil pemindaian terbaik, gunakan teks yang singkat."
            )

        except UnicodeEncodeError:
            st.error(
                "Code 128 tidak mendukung karakter tertentu pada teks tersebut. "
                "Gunakan huruf Latin, angka, spasi, dan tanda baca standar."
            )
        except Exception as error:
            st.error(f"Barcode gagal dibuat: {error}")
