from pinecone import Pinecone
import os
from dotenv import load_dotenv
import constants

load_dotenv()

# Initialize Pinecone
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index(constants.PINECONE_INDEX_NAME)

# Sample legal data to get started
sample_legal_data = [
    {
        "id": "nbfc-1",
        "values": [0.1] * 1024,  # Dummy embedding vector
        "metadata": {
            "text": "NBFC stands for Non-Banking Financial Company. NBFCs are financial institutions that provide banking services without meeting the legal definition of a bank. They offer loans, advances, acquisition of shares/stocks/bonds/debentures/securities, leasing, hire-purchase, insurance business, chit business but do not accept demand deposits like banks. NBFCs are regulated by the Reserve Bank of India (RBI) under the RBI Act, 1934."
        }
    },
    {
        "id": "patent-1", 
        "values": [0.2] * 1024,  # Dummy embedding vector
        "metadata": {
            "text": "Patent filing process in India: 1) Conduct patent search to ensure novelty 2) Prepare and file patent application with required documents 3) Request for examination within 48 months 4) Respond to examination reports 5) Patent grant after successful examination. The process typically takes 3-5 years. Patent applications are filed with the Indian Patent Office and must meet criteria of novelty, inventive step, and industrial application."
        }
    },
    {
        "id": "litigation-1",
        "values": [0.3] * 1024,  # Dummy embedding vector  
        "metadata": {
            "text": "Civil litigation process in India involves: 1) Filing of plaint/petition in appropriate court 2) Service of summons to defendant 3) Filing of written statement by defendant 4) Framing of issues 5) Evidence stage (examination of witnesses) 6) Final arguments 7) Judgment. Courts follow Civil Procedure Code, 1908. Alternative Dispute Resolution mechanisms like mediation and arbitration are also available."
        }
    }
]

# Upsert sample data to different namespaces
print("Adding sample legal data to Pinecone...")

# Add to finance-laws namespace
index.upsert(
    vectors=[sample_legal_data[0]],
    namespace="finance-laws"
)

# Add to litigation namespace  
index.upsert(
    vectors=[sample_legal_data[1], sample_legal_data[2]],
    namespace="litigation"
)

print("Sample data added successfully!")
print(f"Index stats: {index.describe_index_stats()}")