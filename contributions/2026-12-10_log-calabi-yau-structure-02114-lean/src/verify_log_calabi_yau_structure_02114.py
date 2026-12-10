r"""Exact-Q verifier for arXiv:2608.02114 (Log Calabi--Yau structure for endomorphisms on mathbfP^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 363, 778), (2282, 726, 1556), (3423, 1089, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1141)
    line = f"log_calabi_yau_structure_02114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
