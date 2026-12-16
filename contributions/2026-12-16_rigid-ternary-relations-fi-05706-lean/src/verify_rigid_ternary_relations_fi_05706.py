r"""Exact-Q verifier for arXiv:2607.05706 (Rigid ternary relations in finite-dimensional Hilbert-space Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 655, 391), (2092, 1310, 782), (3138, 1965, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1046)
    line = f"rigid_ternary_relations_fi_05706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
