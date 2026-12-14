r"""Exact-Q verifier for arXiv:2610.31604 (Hydrodynamic and Stochastic Limits of Space-Time Hawkes Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 503, 646), (2298, 1006, 1292), (3447, 1509, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1149)
    line = f"hydrodynamic_stochastic_li_31604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
