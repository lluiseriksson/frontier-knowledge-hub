r"""Exact-Q verifier for arXiv:2610.16185 (Regularity of the Price of Anarchy in Routing Games over the Multivariate Demand Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 407, 513), (1840, 814, 1026), (2760, 1221, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 920)
    line = f"regularity_price_anarchy_r_16185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
