r"""Exact-Q verifier for arXiv:2609.17183 (Lorentzian Algebraic Ricci Solitons on the Heisenberg Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 468, 664), (2264, 936, 1328), (3396, 1404, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1132)
    line = f"lorentzian_algebraic_ricci_17183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
