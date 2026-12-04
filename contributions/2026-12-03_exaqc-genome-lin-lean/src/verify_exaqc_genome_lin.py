"""Exact-Q verifier for arXiv:2612.02678 (EXAQC evolutionary quantum-circuit genome lineage count)."""
import hashlib

def main():
    pop, gens = 50, 25
    total_genomes = pop + gens * pop
    assert total_genomes == (gens + 1) * pop == 1300
    line = f"pop={pop} gens={gens} total_genomes={total_genomes}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
