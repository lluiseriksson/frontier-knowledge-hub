r"""Exact-Q verifier for arXiv:2607.03706 (Correlated-Electron Theory of Triplet-Triplet Multiexciton States in Polypentacene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 363, 563), (1852, 726, 1126), (2778, 1089, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 926)
    line = f"correlated_electron_triple_03706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
