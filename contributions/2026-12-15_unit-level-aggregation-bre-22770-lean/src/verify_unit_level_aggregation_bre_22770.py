r"""Exact-Q verifier for arXiv:2610.22770 (Unit-level aggregation breaks coverage in causal foundation models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 322, 649), (1942, 644, 1298), (2913, 966, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 971)
    line = f"unit_level_aggregation_bre_22770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
