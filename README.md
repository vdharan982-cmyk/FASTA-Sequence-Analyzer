# FASTA Sequence Analyzer

## Project Overview
A Python-based bioinformatics tool that reads FASTA files and calculates basic nucleotide sequence properties.

## Objectives
- Parse FASTA sequence files automatically.
- Calculate sequence length.
- Determine nucleotide composition (A, T, G, C).
- Calculate GC content percentage.
- Generate an analysis report.

## Technologies Used
- Python 3.13.5
- FASTA sequence format
- NCBI Nucleotide Database

## Datasets Used

| Gene | NCBI Accession |
|---|---|
| Human TP53 | NM_000546.6 |
| Human BRCA2 | NM_000059.4 |

## Execution

```bash
python3 fasta_analyzer.py

Enter the FASTA filename when prompted.

## Output
The program generates `analysis_report.txt` containing sequence length, nucleotide composition and GC content.

## Developer
Vidhyadharan S

## Data Source
NCBI Nucleotide Database: https://www.ncbi.nlm.nih.gov/