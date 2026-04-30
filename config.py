import os
import json
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

# --- PATH SETUP ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# --- BLOCKCHAIN CONFIG ---
CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS", "0x663101bd02258939D30a34EFebefB7b094f0C32E")
RPC_URL = os.getenv("RPC_URL", "https://ethereum-sepolia-rpc.publicnode.com")

# --- BRANDING & TEXT ---
APP_NAME = "Innovative Movers"
TAGLINE  = "Trustless Logistics, Cryptographic Proof"

BUSINESS_OVERVIEW = """
Innovative Movers was founded to bridge the trust gap in international logistics. 
By utilizing blockchain technology, we provide an immutable ledger that records 
every step of a shipment's journey, ensuring transparency from the factory floor 
to the buyer's doorstep.
"""

FOUNDERS = [
    {"name": "Founder One", "role": "Logistics Expert", "bio": "15 years in global supply chain management."},
    {"name": "Founder Two", "role": "Blockchain Architect", "bio": "Specialist in Solidity and decentralized systems."}
]

# --- UI SETTINGS ---
THEME_COLOR = "#FF4B4B" 
SECONDARY_BG = "#FFF5F5"