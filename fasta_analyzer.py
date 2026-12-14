
from collections import Counter


def parse_fasta(filename):
    records = []
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    records.append((header, "".join(sequence)))

                header = line[1:]
                sequence = []
            else:
                if header is None:
                    raise ValueError("Invalid FASTA format")

                sequence.append(line.upper())

    if header is not None:
        records.append((header, "".join(sequence)))

    return records


def analyze_sequence(sequence):
    counts = Counter(sequence)

    a = counts["A"]
    t = counts["T"]
    g = counts["G"]
    c = counts["C"]

    total = a + t + g + c

    gc_content = ((g + c) / total) * 100 if total else 0

    return {
        "Length": len(sequence),
        "A": a,
        "T": t,
        "G": g,
        "C": c,
        "GC Content": gc_content
    }


def main():
    filename = input("Enter FASTA filename: ")

    records = parse_fasta(filename)

    with open("analysis_report.txt", "a") as report:

        for header, sequence in records:

            result = analyze_sequence(sequence)

            output = (
                f"\nSequence: {header}\n"
                f"Length: {result['Length']}\n"
                f"A: {result['A']}\n"
                f"T: {result['T']}\n"
                f"G: {result['G']}\n"
                f"C: {result['C']}\n"
                f"GC Content: {result['GC Content']:.2f}%\n"
            )

            print(output)
            report.write(output)

    print("Analysis completed!")
    print("Report saved as analysis_report.txt")


if __name__ == "__main__":
    main()
