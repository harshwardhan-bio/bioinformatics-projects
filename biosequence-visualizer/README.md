# BioSequence Visualizer 🧬📊

An Object-Oriented Python application built with **Biopython** and **Matplotlib** to fetch gene sequences directly from **NCBI Entrez** (by gene name + organism or by Accession/NCBI ID) or analyze manual DNA inputs, then visualize nucleotide distributions and GC/AT ratios.

## Features

- 🌐 **Automatic NCBI Fetching (`BioSequence.from_ncbi`)**:
  - Search by **gene symbol + organism** (e.g., `HBB` in `Homo sapiens`) via `Entrez.esearch` & `Entrez.efetch`.
  - Fetch directly by **NCBI Accession / Record ID** (e.g., `NM_000518.5`).
- 🏗️ **Object-Oriented Design (`BioSequence` class)**: Encapsulates sequence attributes, analysis metrics, and plotting tools.
- 🧬 **Biopython Integration**: Uses `Bio.Entrez`, `Bio.SeqIO`, `Bio.Seq.Seq`, and `gc_fraction` for sequence retrieval, base counting, and reverse complementation.
- 📊 **Matplotlib Visualizations**:
  - **Bar Chart**: Visualizes individual nucleotide counts (`A`, `T`, `G`, `C`).
  - **Pie Chart**: Displays exact percentage breakdown of GC vs AT content.
- ⚠️ **Sequence Validation**: Supports standard IUPAC DNA bases and catches empty or invalid inputs.

## Example Usage

### Fetch from NCBI by Gene + Organism or Accession ID

```python
from biosequence import BioSequence

# Option 1: Fetch automatically by gene name and organism
hbb = BioSequence.from_ncbi(gene_name="HBB", organism="Homo sapiens")
hbb.summary()
hbb.plot_distribution()
hbb.plot_gc_at_ratio()

# Option 2: Fetch directly by NCBI Accession / ID
tp53 = BioSequence.from_ncbi(record_id="NM_000546.6")
tp53.summary()

# Option 3: Analyze a manual DNA sequence
sample = BioSequence("AGCTAATTGGCA", name="Test Gene 1")
sample.summary()
```

## Output Example (`HBB` in `Homo sapiens`)

```text
==== Sequence Summary ====
Sequence name      : HBB (Homo sapiens) [NM_000518.5]
Accession ID       : NM_000518.5
Sequence Length    : 628 bp
GC Content         : 51.27%
AT Content         : 48.73%
Base Counts        : {'A': 152, 'T': 154, 'G': 161, 'C': 161}
Ambiguous Bases(N) : 0
Reverse Complement : GCAATGAAAATAAATGTTTTTTATTAGGCAGAATCCAGATGCTCAAGGCCCTTCATAATA... (628 bp)
==========================
```

## Technologies Used

- **Python 3**
- **Biopython** (`Bio.Entrez`, `Bio.SeqIO`, `Bio.Seq`, `Bio.SeqUtils`)
- **Matplotlib** (`pyplot`)

## Run it yourself

```bash
git clone https://github.com/harshwardhan-bio/bioinformatics-projects.git
cd bioinformatics-projects/biosequence-visualizer
python biosequence.py
```
