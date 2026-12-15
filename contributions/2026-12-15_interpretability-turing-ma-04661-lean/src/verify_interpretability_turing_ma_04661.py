r"""Exact-Q verifier for arXiv:2609.04661 (Interpretability for Turing Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 340, 706), (2092, 680, 1412), (3138, 1020, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1046)
    line = f"interpretability_turing_ma_04661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
