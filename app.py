
import streamlit as st
import tempfile
import os

from modules.video_reader import (
    get_video_info,
    read_frame_pair
)

from modules.frame_difference import (
    calculate_frame_difference
)


st.set_page_config(
    page_title="Video Compression Simulator",
    layout="wide"
)

st.title("Video Compression Simulator")

st.write(
    "An educational application for understanding "
    "video compression algorithms."
)

st.divider()

uploaded_file = st.file_uploader(
    "Upload your video",
    type=["mp4", "avi", "mov", "mkv"]
)


if uploaded_file is not None:

    video_path = None

    try:

        suffix = os.path.splitext(uploaded_file.name)[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix
        ) as temp_file:

            temp_file.write(uploaded_file.getbuffer())
            video_path = temp_file.name

        info = get_video_info(video_path)

        st.success("Video loaded successfully!")

        # VIDEO INFORMATION
        st.subheader("Video Information")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Width", info["width"])
        col2.metric("Height", info["height"])
        col3.metric("FPS", round(info["fps"], 2))
        col4.metric("Total Frames", info["frame_count"])

        st.write(
            f"**Duration:** {info['duration']:.2f} seconds"
        )

        st.divider()

        # ORIGINAL VIDEO
        st.subheader("Original Video")

        st.video(uploaded_file)

        st.divider()

        # FRAME DIFFERENCING
        st.header("Frame Differencing")

        st.write(
            "Compare two consecutive frames "
            "and detect the changed pixels."
        )

        if info["frame_count"] < 2:
            st.warning("Video must contain at least two frames.")

        else:

            frame_index = st.slider(
                "Select First Frame",
                min_value=0,
                max_value=info["frame_count"] - 2,
                value=0
            )

            threshold = st.slider(
                "Difference Threshold",
                min_value=0,
                max_value=255,
                value=25
            )

            frame1, frame2 = read_frame_pair(
                video_path,
                frame_index
            )

            result = calculate_frame_difference(
                frame1,
                frame2,
                threshold
            )

            # DISPLAY FRAMES
            st.subheader("Original Frames")

            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    frame1,
                    channels="BGR",
                    caption=f"Frame {frame_index}",
                    use_container_width=True
                )

            with col2:
                st.image(
                    frame2,
                    channels="BGR",
                    caption=f"Frame {frame_index + 1}",
                    use_container_width=True
                )

            # DISPLAY DIFFERENCE
            st.subheader("Difference Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    result["gray_difference"],
                    caption="Difference Image",
                    use_container_width=True
                )

            with col2:
                st.image(
                    result["binary_mask"],
                    caption="Binary Difference Mask",
                    use_container_width=True
                )

            # METRICS
            st.subheader("Analysis Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Changed Pixels",
                f"{result['changed_pixels']:,}"
            )

            col2.metric(
                "Changed Percentage",
                f"{result['changed_percentage']:.2f}%"
            )

            col3.metric(
                "Average Difference",
                f"{result['average_difference']:.2f}"
            )

            st.info(
                "White pixels represent changed areas. "
                "Black pixels represent unchanged or "
                "below-threshold areas."
            )

    except Exception as error:

        st.error(f"Error: {error}")

    finally:

        if video_path and os.path.exists(video_path):
            os.remove(video_path)

else:

    st.info("Please upload a video to get started.")
