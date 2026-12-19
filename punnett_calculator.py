def is_valid(genotype):
    # A valid genotype is 2 letters of the same gene, like Aa, AA, or aa
    return (
        len(genotype) == 2
        and genotype.isalpha()
        and genotype[0].lower() == genotype[1].lower()
    )

def make_grid(parent1, parent2):
    # Each parent gives one allele. Combine every pair from the two parents.
    grid = []
    for allele1 in parent1:
        row = []
        for allele2 in parent2:
            # Put the uppercase (dominant) allele first, so "aA" becomes "Aa"
            pair = "".join(sorted([allele1, allele2], key=lambda x: (x.islower(), x)))
            row.append(pair)
        grid.append(row)
    return grid

def print_grid(parent1, parent2, grid):
    print("\n" + " " * 5 + "".join(f"{allele:<5}" for allele in parent2))
    for allele, row in zip(parent1, grid):
        print(f"{allele:<5}" + "".join(f"{genotype:<5}" for genotype in row))

def summarize(grid):
    genotypes = [g for row in grid for g in row]
    total = len(genotypes)

    print("\nGenotype ratios:")
    counts = {}
    for g in genotypes:
        counts[g] = counts.get(g, 0) + 1
    for g in sorted(counts):
        print(f"  {g}: {counts[g]}/{total}")

    # Any genotype with an uppercase letter shows the dominant trait
    dominant = sum(1 for g in genotypes if g[0].isupper())
    print("\nPhenotype ratios:")
    print(f"  Dominant: {dominant}/{total}")
    print(f"  Recessive: {total - dominant}/{total}")

def main():
    print("Punnett Square Genetics Calculator")
    print("Enter each parent's genotype using two letters, like Aa, AA, or aa.")
    parent1 = input("Parent 1 genotype: ").strip()
    parent2 = input("Parent 2 genotype: ").strip()

    if not (is_valid(parent1) and is_valid(parent2)):
        print("Invalid genotype. Use two letters of the same gene, like Aa or bb.")
        return

    grid = make_grid(parent1, parent2)
    print_grid(parent1, parent2, grid)
    summarize(grid)

if __name__ == "__main__":
    main()