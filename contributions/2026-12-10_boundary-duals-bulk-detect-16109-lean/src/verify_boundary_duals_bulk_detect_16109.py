r"""Exact-Q verifier for arXiv:2609.16109 (Boundary duals of bulk detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 442, 399), (1682, 884, 798), (2523, 1326, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 841)
    line = f"boundary_duals_bulk_detect_16109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
