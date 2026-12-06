
# DNA Sequence Analyzer

A web app for analyzing DNA sequences, built with Python, Streamlit and Biopython.

**Live app:** [https://mj-dna-analyzer.streamlit.app/]

![App screenshot](screenshot.png)

## Why I built it
I am learning bioinformatics and genomics. I built this tool to practice
reading FASTA files, calculating sequence statistics, and translating DNA
into protein.

## Features
- Paste a sequence or upload a FASTA file (multiple sequences supported)
- Length, base counts and GC content
- Reverse complement
- Translation to protein using the full codon table
- Results table with CSV download


## Tools used
Python, Streamlit, Biopython, pandas

## Run it on your computer
1. Install the packages: pip install -r requirements.txt
2. Start the app: streamlit run app.py

## What I learned
- Reading FASTA files with Biopython
- Validating input so the app never crashes
- Building and deploying a web app

## Future plans
- Find open reading frames (ORFs)
- Support protein sequences
- Compare two sequences

## Author
Opara Mary-Jane