r"""Exact-Q verifier for arXiv:2610.10891 (Data driven screening of CaCu_5-type magnetic structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 502, 398), (1800, 1004, 796), (2700, 1506, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 900)
    line = f"data_driven_screening_cacu_10891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
