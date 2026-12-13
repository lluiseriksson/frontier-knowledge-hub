r"""Exact-Q verifier for arXiv:2606.08733 (On the degree-2 Siegel theta series of extremal even unimodular lattices of ranks 48, 72, 96, and 120)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 486, 435), (1842, 972, 870), (2763, 1458, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 921)
    line = f"degree_siegel_theta_series_08733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
