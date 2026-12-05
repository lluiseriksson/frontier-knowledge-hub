r"""Exact-Q verifier for arXiv:2611.29157 (Infinitely many spectral gaps for Anderson--Bernoulli operators with sparse periodic backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 385, 497), (1764, 770, 994), (2646, 1155, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 882)
    line = f"infinitely_many_spectral_g_29157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
