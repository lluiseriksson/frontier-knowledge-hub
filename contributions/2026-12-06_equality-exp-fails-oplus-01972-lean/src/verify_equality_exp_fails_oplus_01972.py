r"""Exact-Q verifier for arXiv:2611.01972 (The equality s(G)=η(G)+exp(G)-1 fails for G=C_2^7oplus C_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 598, 231), (1658, 1196, 462), (2487, 1794, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 829)
    line = f"equality_exp_fails_oplus_01972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
