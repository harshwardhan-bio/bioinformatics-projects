from io import StringIO
from matplotlib import pyplot as plt
from Bio import Entrez, SeqIO
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction


class BioSequence:
    def __init__(self, sequence_str, name="Unknown Sequence", accession_id=None):
        self.seq = Seq(sequence_str.strip().upper())
        self.name = name
        self.accession_id = accession_id
        self.length = len(self.seq)

        self._validate()
        self.analysis()

    def _validate(self):
        if self.length == 0:
            raise ValueError("Sequence cannot be empty.")
        valid_bases = set("ATGCNRYWSKMBDHV")
        for base in self.seq:
            if base not in valid_bases:
                raise ValueError(f"Invalid base '{base}' found in sequence.")

    @classmethod
    def from_ncbi(
        cls,
        gene_name=None,
        organism=None,
        record_id=None,
        email="harshwardhan8851@gmail.com",
    ):
        Entrez.email = email

        if not record_id:
            if not gene_name or not organism:
                raise ValueError("Provide either 'record_id' or both 'gene_name' and 'organism'.")
            query = f"({gene_name}[Gene]) AND {organism}[Organism] AND refseq[filter] AND biomol_mrna[Properties]"
            handle = Entrez.esearch(db="nucleotide", term=query, retmax=1)
            result = Entrez.read(handle)
            handle.close()
            ids = result.get("IdList", [])
            if not ids:
                raise LookupError(f"No NCBI RefSeq mRNA record found for {gene_name} in {organism}.")
            record_id = ids[0]

        handle = Entrez.efetch(db="nucleotide", id=record_id, rettype="fasta", retmode="text")
        fasta_text = handle.read()
        handle.close()

        seq_record = SeqIO.read(StringIO(fasta_text), "fasta")
        if gene_name and organism:
            label = f"{gene_name.upper()} ({organism}) [{seq_record.id}]"
        else:
            label = seq_record.description or seq_record.id

        return cls(str(seq_record.seq), name=label, accession_id=seq_record.id)

    def analysis(self):
        self.gc_content = gc_fraction(self.seq) * 100
        self.at_content = 100 - self.gc_content
        self.dna_count = {
            "A": self.seq.count("A"),
            "T": self.seq.count("T"),
            "G": self.seq.count("G"),
            "C": self.seq.count("C"),
        }
        self.ambiguous_count = self.seq.count("N")
        self.reverse_complement = self.seq.reverse_complement()

    def summary(self):
        print("==== Sequence Summary ====")
        print(f"Sequence name      : {self.name}")
        if self.accession_id:
            print(f"Accession ID       : {self.accession_id}")
        print(f"Sequence Length    : {self.length} bp")
        print(f"GC Content         : {self.gc_content:.2f}%")
        print(f"AT Content         : {self.at_content:.2f}%")
        print(f"Base Counts        : {self.dna_count}")
        print(f"Ambiguous Bases(N) : {self.ambiguous_count}")
        rev_preview = (
            f"{self.reverse_complement[:60]}... ({self.length} bp)"
            if self.length > 60
            else str(self.reverse_complement)
        )
        print(f"Reverse Complement : {rev_preview}")
        print("=" * 26)

    def plot_distribution(self):
        self.bases = ["A", "T", "G", "C"]
        self.count = list(self.dna_count.values())
        self.plot = plt.bar(self.bases, self.count)
        plt.title(f"Nucleotide Distribution - {self.name}")
        plt.xlabel("Nucleotide")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.show()

    def plot_gc_at_ratio(self):
        labels = ["GC Content", "AT Content"]
        ratios = [self.gc_content, self.at_content]
        self.plot = plt.pie(ratios, labels=labels, autopct="%1.1f%%")
        plt.title(f"GC / AT Ratio - {self.name}")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    print("BioSequence Visualizer")
    print("1. Fetch from NCBI (Gene Name + Organism)")
    print("2. Fetch from NCBI (Accession / NCBI ID)")
    print("3. Enter DNA sequence manually")
    choice = input("Choose an option (1/2/3): ").strip()

    if choice == "1":
        gene = input("Enter gene symbol (e.g., HBB, TP53): ").strip()
        organism = input("Enter organism name (e.g., Homo sapiens): ").strip()
        sample = BioSequence.from_ncbi(gene_name=gene, organism=organism)
    elif choice == "2":
        ncbi_id = input("Enter NCBI Accession or ID (e.g., NM_000518.5): ").strip()
        sample = BioSequence.from_ncbi(record_id=ncbi_id)
    elif choice == "3":
        user_sequence = input("Enter a DNA sequence: ").strip()
        user_name = input("Enter sequence name (optional): ").strip() or "User Sequence"
        sample = BioSequence(user_sequence, name=user_name)
    else:
        raise ValueError("Invalid option selected. Please choose 1, 2, or 3.")

    sample.summary()
    sample.plot_distribution()
    sample.plot_gc_at_ratio()
