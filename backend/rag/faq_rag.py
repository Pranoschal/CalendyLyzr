import json
import os
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

class FAQRetriever:
    def __init__(self):
        self.vector_store = None
        self.embeddings = OpenAIEmbeddings()
        self._initialize_faq_database()
    
    def _initialize_faq_database(self):
        """Initialize FAQ vector database"""
        # Load FAQ data
        faq_data = self._load_faq_data()
        
        # Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        
        documents = []
        for category, items in faq_data.items():
            for item in items:
                doc_text = f"Category: {category}\nQuestion: {item['question']}\nAnswer: {item['answer']}"
                documents.extend(text_splitter.split_text(doc_text))
        
        # Create vector store
        self.vector_store = Chroma.from_texts(
            texts=documents,
            embedding=self.embeddings,
            persist_directory="./data/vectordb"
        )
    
    def _load_faq_data(self) -> dict:
        """Load FAQ data from JSON file"""
        faq_file = "data/clinic_info.json"
        
        if os.path.exists(faq_file):
            with open(faq_file, 'r') as f:
                return json.load(f)
        
        # Default FAQ data if file doesn't exist
        return {
            "clinic_details": [
                {
                    "question": "Where is the clinic located?",
                    "answer": "HealthCare Plus Clinic is located at 123 Medical Center Drive, Suite 100, New York, NY 10001."
                },
                {
                    "question": "What are your hours of operation?",
                    "answer": "We are open Monday through Friday, 9:00 AM to 5:00 PM. We are closed on weekends and holidays."
                },
                {
                    "question": "Is there parking available?",
                    "answer": "Yes, we have a dedicated parking lot with 50 spaces. Parking is free for all patients."
                }
            ],
            "insurance_billing": [
                {
                    "question": "What insurance do you accept?",
                    "answer": "We accept most major insurance providers including Blue Cross Blue Shield, Aetna, Cigna, UnitedHealthcare, and Medicare. We also accept self-pay patients."
                },
                {
                    "question": "What payment methods do you accept?",
                    "answer": "We accept cash, credit cards (Visa, Mastercard, American Express), and insurance billing."
                }
            ],
            "policies": [
                {
                    "question": "What is your cancellation policy?",
                    "answer": "We require 24 hours notice for cancellations. Cancellations made with less than 24 hours notice may incur a $50 fee."
                },
                {
                    "question": "What if I'm late for my appointment?",
                    "answer": "Please arrive 10-15 minutes early. If you're more than 15 minutes late, we may need to reschedule your appointment."
                }
            ]
        }
    
    def retrieve(self, query: str, k: int = 3) -> str:
        """Retrieve relevant FAQ information"""
        if self.vector_store is None:
            return "No FAQ information available."
        
        try:
            results = self.vector_store.similarity_search(query, k=k)
            context = "\n\n".join([doc.page_content for doc in results])
            return context
        except Exception as e:
            print(f"Error retrieving FAQ: {e}")
            return "Unable to retrieve FAQ information."
