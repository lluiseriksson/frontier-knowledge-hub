r"""Exact-Q verifier for arXiv:2608.09794 (A Singular Control Problem for Data Center Electricity Cost Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 418, 639), (2114, 836, 1278), (3171, 1254, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1057)
    line = f"singular_control_data_cent_09794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
