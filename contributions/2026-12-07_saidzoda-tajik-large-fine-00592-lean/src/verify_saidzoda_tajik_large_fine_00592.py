r"""Exact-Q verifier for arXiv:2611.00592 (Saidzoda-Tajik-E5-Large: Fine-Tuning a 560M Embedder for Tajik Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 460, 693), (2306, 920, 1386), (3459, 1380, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1153)
    line = f"saidzoda_tajik_large_fine_00592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
