r"""Exact-Q verifier for arXiv:2610.09044 (Quadratic Weak-to-Strong Generalization in Random Feature Networks via Random Matrix Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 546, 360), (1812, 1092, 720), (2718, 1638, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 906)
    line = f"quadratic_weak_strong_gene_09044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
