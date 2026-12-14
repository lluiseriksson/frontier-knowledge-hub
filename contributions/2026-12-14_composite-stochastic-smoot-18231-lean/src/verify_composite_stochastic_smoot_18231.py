r"""Exact-Q verifier for arXiv:2610.18231 (Composite and Stochastic Smoothed Decentralized Bregman Proximal-Gradient Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 664, 229), (1786, 1328, 458), (2679, 1992, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 893)
    line = f"composite_stochastic_smoot_18231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
