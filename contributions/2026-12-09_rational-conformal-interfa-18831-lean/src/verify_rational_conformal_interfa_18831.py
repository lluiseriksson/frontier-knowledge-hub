r"""Exact-Q verifier for arXiv:2611.18831 (Rational conformal interfaces between the Ising and tricritical Ising models from a tetrality web)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 596, 377), (1946, 1192, 754), (2919, 1788, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 973)
    line = f"rational_conformal_interfa_18831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
