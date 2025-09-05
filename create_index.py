from pinecone import Pinecone, ServerlessSpec
import os
from dotenv import load_dotenv
import constants
import time

load_dotenv()

# Initialize Pinecone
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# Create index if it doesn't exist
existing_indexes = [index_info["name"] for index_info in pc.list_indexes()]

if constants.PINECONE_INDEX_NAME not in existing_indexes:
    print(f"Creating index: {constants.PINECONE_INDEX_NAME}")
    pc.create_index(
        name=constants.PINECONE_INDEX_NAME,
        dimension=1024,
        metric="cosine",
        spec=ServerlessSpec(
            cloud=os.getenv("PINECONE_CLOUD"),
            region=os.getenv("PINECONE_REGION"),
        ),
    )
    
    # Wait for index to be ready
    while not pc.describe_index(constants.PINECONE_INDEX_NAME).status["ready"]:
        print("Waiting for index to be ready...")
        time.sleep(1)
    
    print(f"Index {constants.PINECONE_INDEX_NAME} created successfully!")
else:
    print(f"Index {constants.PINECONE_INDEX_NAME} already exists")

print("Index status:")
print(pc.describe_index(constants.PINECONE_INDEX_NAME))