import re
import nltk
from nltk.corpus import stopwords
nltk.download('stopwords')
from upload import a




def preprocess(text):
    # Convert to lowercase
    text = text.lower()
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    # Remove punctuation and special characters
    text = re.sub(r'[^a-z\s]', '', text)
    # Tokenize
    words = text.split()
    # Remove stopwords
    filtered_words = [word for word in words if word not in stop_words]
    # Join back to string
    return ' '.join(filtered_words)

# Apply preprocessing to each document
preprocessed_docs = []
for doc in a:
    cleaned_text = preprocess(doc.page_content)
    preprocessed_docs.append(cleaned_text)

print(preprocessed_docs)

# import os
# from dotenv import load_dotenv

# # Load .env file
# load_dotenv()
# print("API key loaded:", "OPENAI_API_KEY" in os.environ)