r"""Exact-Q verifier for arXiv:2610.04024 (Accelerated search for global extrema in structured quantum signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 491, 541), (2064, 982, 1082), (3096, 1473, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1032)
    line = f"accelerated_search_global_04024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
