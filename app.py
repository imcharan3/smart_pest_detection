import streamlit as st
from PIL import Image
import tensorflow as tf
from bs4 import BeautifulSoup  

import requests
configuration={'batchsize':32,'img_size':256,
               'learningrate':0.001,
               'n_epoches':12,
               "num_classes":12,
               'droupoutrate':0.0,
               'regularization_rate':0.0 ,
               'num_filters':6,
               "kernelsize":3,
               "n_strides":1,
               'poolsize':2,
               'N_DENSE_1':100,
               'N_DENSE_2':10,
}
# Load the model for testing
loaded_model = tf.keras.models.load_model(
    'pests_detection_model.h5',
    compile=False
)


# Define the class names (replace with your actual class names)
class_names = ["ants", 'bees', 'beetle', 'caterpillar', 'earthworms', 'earwig', 'grasshopper', 'moth', 'slug', 'snail',
               'wasp', 'weevil']
st.markdown(
    """
    <style>
    /* Apply background image to the main content area */
    .main {
        background-image: url("https://www.emtecpestcontrol.com/wp-content/uploads/bb-plugin/cache/pest-control-myth-landscape-e0d9ce27302a97f152fa2c26bde899fd-.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """,
    unsafe_allow_html=True
    )
# Function to preprocess the image and make predictions
def predict_with_model(image):
    # Load and preprocess the image
    processed_image = image.resize((configuration["img_size"], configuration["img_size"]))
    processed_image = tf.keras.preprocessing.image.img_to_array(processed_image)
    processed_image = tf.expand_dims(processed_image, axis=0)

    # Make predictions
    predictions = loaded_model(processed_image)

    # Get the predicted class
    predicted_class = class_names[tf.argmax(predictions, axis=-1).numpy()[0]]

    return predicted_class.upper()
# Function to search and display images based on a query using Google Images
def box(disease_name):
    return f"""
        <div style="
            background-color: rgba(160, 247, 148, 0.8);
            padding: 10px;
            border-radius: 10px;
            text-align: center;
            font-size: 50px;
            width:50%,
            color: black;">
            {disease_name}
        </div>
    """
def search_and_display_images(query, num_images=8):
    try:
        # Initialize an empty list for image URLs
        k=[]  
        # Initialize an index for iterating through the list of images
        idx=0  
        # Construct Google Images search URL
        url = f"https://www.google.com/search?q={query}&tbm=isch"  
         # Make an HTTP request to the URL
        response = requests.get(url) 
        # Parse the HTML content with BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")  
        # Initialize an empty list for storing image URLs
        images = []  
        # Iterate through image tags in the HTML content
        for img in soup.find_all("img"):  
             # Limit the number of images to the specified amount
            if len(images) == num_images: 
                break
            # Get the image source URL
            src = img.get("src")  
            # Check if the source URL is valid
            if src.startswith("http") and not src.endswith("gif"):  
                # Add the image URL to the list
                images.append(src)  
        # Iterate through the list of image URLs
        for image in images:  
            # Add each image URL to the list 'k'
            k.append(image)  
        # Reset the index for iterating through the list of image URLs
        idx = 0  
        # Iterate through the list of image URLs
        while idx < len(k):
            # Iterate through the columns in a 4-column layout 
            for _ in range(len(k)): 
                # Create 4 columns for displaying images 
                cols = st.columns(4)  
                # Display the first image in the first column
                cols[0].image(k[idx], width=150)  
                idx += 1 
                # Move to the next image in the list
                cols[1].image(k[idx], width=150)
                # Display the second image in the second column
                idx += 1  
                # Move to the next image in the list
                cols[2].image(k[idx], width=150)  
                # Display the third image in the third column
                idx += 1  
                # Move to the next image in the list
                cols[3].image(k[idx], width= 150)  
                # Display the fourth image in the fourth column
                idx = idx + 1  
                # Move to the next image in the list
    except:
         # Handle exceptions gracefully if there is an error while displaying images
        pass 
def main():
    st.markdown('<h1 style="text-align: center; color: red;">Pest Detection System 🪲</h1>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        col1,col2,col3=st.columns([1,3,1])
        col2.image(image, caption="Uploaded Image.", use_column_width=True)
        col1,col2,col3=st.columns([2,2,1])
        if col2.button("Predict",type='primary'):
            result = predict_with_model(image)
            st.markdown(box(result), unsafe_allow_html=True)
            st.divider()
            text = f"pesticides for {result}"
            search_and_display_images(text)

if __name__ == "__main__":
    main()
