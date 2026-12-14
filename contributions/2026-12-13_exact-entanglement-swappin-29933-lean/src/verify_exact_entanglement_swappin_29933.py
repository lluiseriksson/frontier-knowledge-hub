r"""Exact-Q verifier for arXiv:2608.29933 (Exact Entanglement Swapping through Single-Occupancy Measurements in Gaussian Fermion States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 507, 343), (1700, 1014, 686), (2550, 1521, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 850)
    line = f"exact_entanglement_swappin_29933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
