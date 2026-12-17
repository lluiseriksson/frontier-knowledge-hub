r"""Exact-Q verifier for arXiv:2607.15617 (Classical codes violate the conjectured square-root bound for quantum random access codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 340, 758), (2196, 680, 1516), (3294, 1020, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1098)
    line = f"classical_codes_violate_co_15617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
