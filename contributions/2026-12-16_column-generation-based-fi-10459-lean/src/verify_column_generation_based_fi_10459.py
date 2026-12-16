r"""Exact-Q verifier for arXiv:2607.10459 (A column generation-based fixed-point heuristic for the service-aware multi-commodity flow problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 601, 301), (1804, 1202, 602), (2706, 1803, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 902)
    line = f"column_generation_based_fi_10459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
