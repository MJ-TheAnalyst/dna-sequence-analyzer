from io import StringIO

import pandas as pd
import streamlit as st
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

st.set_page_config(page_title="DNA Analyzer", page_icon="🧬", layout="wide")

st.title("DNA Sequence Analyzer")

# ---------- Sidebar inputs ----------
uploaded = st.sidebar.file_uploader("Upload a FASTA file", type=["fasta", "fa", "txt"])
typed = st.sidebar.text_input("Or paste a sequence:")

# ---------- Read the file ----------
sequences = {}

if uploaded is not None:
    text = uploaded.read().decode("utf-8-sig")
    for record in SeqIO.parse(StringIO(text), "fasta"):
        sequences[record.id] = str(record.seq).upper()

# ---------- Choose the active sequence ----------
if sequences:
    chosen = st.sidebar.selectbox("Choose a sequence", list(sequences.keys()))
    sequence = sequences[chosen]
else:
    sequence = typed.strip().upper()

is_valid = bool(sequence) and set(sequence) <= set("ATGC")

# ---------- Tabs ----------
tab1, tab2, tab3 = st.tabs(["Summary", "Sequence tools", "All sequences"])

with tab1:
    if not sequence:
        st.info("Upload a file or paste a sequence in the sidebar.")
    elif not is_valid:
        st.error("Sequence is invalid")
        st.write("Characters found:", sorted(set(sequence)))
    else:
        g = sequence.count("G")
        c = sequence.count("C")
        gc_content = gc_fraction(sequence) * 100

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Length", len(sequence))
        col2.metric("GC content (%)", round(gc_content, 2))
        col3.metric("A count", sequence.count("A"))
        col4.metric("T count", sequence.count("T"))

        counts = {
            "A": sequence.count("A"),
            "T": sequence.count("T"),
            "G": g,
            "C": c,
        }
        st.bar_chart(counts, color = "#4A6644")

with tab2:
    if is_valid:
        dna = Seq(sequence)

        st.subheader("Reverse complement")
        st.code(str(dna.reverse_complement()))

        trimmed = dna[: len(dna) - len(dna) % 3]
        st.subheader("Protein")
        st.code(str(trimmed.translate()))

        with st.expander("What is a reverse complement?"):
            st.write("The second DNA strand, read in the opposite direction.")
    else:
        st.info("Enter a valid sequence to see these tools.")

with tab3:
    if sequences:
        rows = []
        for name, seq in sequences.items():
            rows.append({
                "Name": name,
                "Length": len(seq),
                "GC content (%)": round(gc_fraction(seq) * 100, 2) if seq else 0,
            })

        df = pd.DataFrame(rows)
        st.dataframe(df)

        csv = df.to_csv(index=False)
        st.download_button("Download table as CSV", csv, "results.csv", "text/csv")
    else:
        st.info("Upload a FASTA file to see all sequences in a table.")