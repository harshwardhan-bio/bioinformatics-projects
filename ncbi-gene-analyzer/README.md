# NCBI Gene Analyzer 🧬🔬

An interactive Jupyter Notebook built with **Biopython**, **Pandas**, **Matplotlib**, and **Seaborn** to fetch RefSeq mRNA orthologs from the **NCBI Entrez** database for any gene and species list, compute pairwise sequence identity, and visualize comparative metrics.

## Features

- 🔍 **Interactive Gene & Species Input**: Query any gene symbol (e.g., `HBB`, `TP53`, `BRCA1`) across a custom comma-separated list of species, with automatic `TP53` → `Trp53` handling for `Mus musculus`.
- 🌐 **NCBI Entrez Integration**: Searches `nucleotide` RefSeq mRNA records via `Entrez.esearch` and downloads FASTA sequences via `Entrez.efetch` with rate-limiting.
- 📋 **Sequence Summary Table**: Computes accession ID, mRNA length (bp), GC%, and ambiguous base (`N`) counts using `Bio.SeqIO` and `gc_fraction`.
- 🧬 **Pairwise Sequence Identity**: Runs global alignment (`Bio.Align.PairwiseAligner`) across all species pairs to build a percentage identity matrix.
- 📊 **Visualizations & Exports**:
  - **Identity Heatmap**: Seaborn heatmap of pairwise sequence identity (`results/<gene>_identity_heatmap.png`).
  - **Metrics Bar Charts**: Side-by-side comparison of mRNA length and GC% across species (`results/<gene>_metrics.png`).
  - **CSV Exports**: Saves summary metrics and identity matrices to `results/<gene>_summary.csv` and `results/<gene>_identity_matrix.csv`.

## Example Usage

When running `NCBI_database.ipynb`, enter your target gene and species at the prompts:

```text
Enter gene symbol: HBB
Enter species separated by commas: Homo sapiens, Pan troglodytes, Macaca mulatta, Bos taurus, Sus scrofa
```

## Example Output (`HBB`)

```text
           Species    Accession ID  Length (bp)   GC %  Ambiguous (N)
0     Homo sapiens     NM_000518.5          628  51.27              0
1  Pan troglodytes     XM_508242.5          639  51.02              0
2   Macaca mulatta  NM_001164428.1          471  54.99              0
3       Bos taurus     NM_173917.2          633  48.66              0
4       Sus scrofa  NM_001144841.1          496  56.25              0
```

## Technologies Used

- **Python 3**
- **Biopython** (`Bio.Entrez`, `Bio.SeqIO`, `Bio.SeqUtils.gc_fraction`, `Bio.Align.PairwiseAligner`)
- **Pandas**
- **Matplotlib** & **Seaborn**

## Run it yourself

```bash
git clone https://github.com/harshwardhan-bio/bioinformatics-projects.git
cd bioinformatics-projects
pip install -r requirements.txt
jupyter notebook ncbi-gene-analyzer/NCBI_database.ipynb
```
