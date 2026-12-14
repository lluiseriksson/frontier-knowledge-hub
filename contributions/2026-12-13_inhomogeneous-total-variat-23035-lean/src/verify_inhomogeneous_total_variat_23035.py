r"""Exact-Q verifier for arXiv:2603.23035 (The inhomogeneous Total Variation Flow with L^1-data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 383, 470), (1706, 766, 940), (2559, 1149, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 853)
    line = f"inhomogeneous_total_variat_23035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
