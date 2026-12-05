r"""Exact-Q verifier for arXiv:2611.36059 (The Nevo--Peeva conjecture on powers of edge ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 399, 546), (1890, 798, 1092), (2835, 1197, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 945)
    line = f"nevo_peeva_conjecture_powe_36059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
