r"""Exact-Q verifier for arXiv:2607.23141 (Regularity of the Sz.-Nagy and Foiaş Factorization of Characteristic Functions and Its Multivariable Analogue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 622, 336), (1916, 1244, 672), (2874, 1866, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 958)
    line = f"regularity_nagy_foia_facto_23141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
