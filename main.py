import io

import qrcode
import streamlit as st
from qrcode.constants import ERROR_CORRECT_M


st.set_page_config(
    page_title="QR Code Generator",
    layout="centered",
)

st.title("QR Code Generator")
st.write(
    "Masukkan kata atau kalimat yang ingin disimpan di dalam QR Code, "
    "kemudian tekan tombol **Generate QR Code**."
)

with st.form("qr_code_form"):
    input_text = st.text_area(
        "Teks QR Code",
        placeholder="Contoh: Selamat datang di aplikasi kami",
        height=140,
        help="Teks dapat berupa kata, kalimat, URL, nomor, atau kombinasi karakter.",
    )

    generate_button = st.form_submit_button(
        "Generate QR Code",
        type="primary",
        use_container_width=True,
    )

if generate_button:
    text = input_text.strip()

    if not text:
        st.warning("Silakan masukkan teks terlebih dahulu.")
    else:
        try:
            qr = qrcode.QRCode(
                version=None,
                error_correction=ERROR_CORRECT_M,
                box_size=12,
                border=4,
            )
            qr.add_data(text)
            qr.make(fit=True)

            qr_image = qr.make_image(
                fill_color="black",
                back_color="white",
            )

            image_buffer = io.BytesIO()
            qr_image.save(image_buffer, format="PNG")
            qr_png = image_buffer.getvalue()

            st.success("QR Code berhasil dibuat.")

            left_column, center_column, right_column = st.columns([1, 3, 1])
            with center_column:
                st.image(
                    qr_png,
                    caption="Hasil QR Code",
                    use_container_width=True,
                )

            st.download_button(
                label="Download QR Code PNG",
                data=qr_png,
                file_name="qr_code.png",
                mime="image/png",
                use_container_width=True,
            )

            with st.expander("Lihat isi QR Code"):
                st.code(text, language=None)

        except Exception as error:
            st.error(f"QR Code gagal dibuat: {error}")
