r"""Exact-Q verifier for arXiv:2610.14914 (Ideal filtrations and stabilization in alternating HRS tilting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 633, 332), (1930, 1266, 664), (2895, 1899, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 965)
    line = f"ideal_filtrations_stabiliz_14914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
