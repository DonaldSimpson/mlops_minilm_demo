#!/usr/bin/env python3
"""
Pre-download the MiniLM model to cache it for faster subsequent runs.
"""

from sentence_transformers import SentenceTransformer
import os

def main():
    print("Downloading MiniLM model to cache...")
    print("This will take a few minutes on first run, but subsequent runs will be much faster.")
    
    # Download the model (this will cache it)
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("✅ Model downloaded and cached successfully!")
    print(f"Cache location: {os.path.expanduser('~/.cache/huggingface')}")

if __name__ == "__main__":
    main()
