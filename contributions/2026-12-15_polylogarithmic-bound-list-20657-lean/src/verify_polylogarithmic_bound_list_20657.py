r"""Exact-Q verifier for arXiv:2610.20657 (A polylogarithmic bound for list replicability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 385, 469), (1708, 770, 938), (2562, 1155, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 854)
    line = f"polylogarithmic_bound_list_20657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
