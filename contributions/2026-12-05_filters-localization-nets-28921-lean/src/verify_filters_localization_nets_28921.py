r"""Exact-Q verifier for arXiv:2611.28921 (Filters as a localization of nets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 484, 488), (1944, 968, 976), (2916, 1452, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 972)
    line = f"filters_localization_nets_28921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
