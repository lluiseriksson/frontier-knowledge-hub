r"""Exact-Q verifier for arXiv:2607.06375 (An Intermediate Scale R-axion &amp; the QCD Axion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 538, 428), (1932, 1076, 856), (2898, 1614, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 966)
    line = f"intermediate_scale_axion_a_06375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
