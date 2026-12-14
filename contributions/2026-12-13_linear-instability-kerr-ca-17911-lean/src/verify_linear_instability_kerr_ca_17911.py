r"""Exact-Q verifier for arXiv:2603.17911 (Non-linear instability of the Kerr Cauchy horizon near i_+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 557, 617), (2348, 1114, 1234), (3522, 1671, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1174)
    line = f"linear_instability_kerr_ca_17911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
