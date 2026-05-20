import streamlit as st
import os
import cv2

st.title("🖼️ Annotated Frames Viewer")

annotated_folder = "outputs/annotated"

if not os.path.exists(annotated_folder):
    st.error("No annotated frames found. Run detection first.")
else:

    files = sorted(os.listdir(annotated_folder))

    if len(files) == 0:
        st.warning("No frames available.")
    else:
        st.success(f"Total Frames: {len(files)}")

        # Display in grid (3 per row)
        cols = st.columns(3)

        for i, file in enumerate(files):

            img_path = os.path.join(annotated_folder, file)
            img = cv2.imread(img_path)

            if img is None:
                continue

            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            with cols[i % 3]:
                st.image(img, caption=file, use_container_width=True)