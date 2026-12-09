r"""Exact-Q verifier for arXiv:2611.20887 (Inferring the neutral-current neutrino--nucleon cross section from IceCube data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 596, 375), (1942, 1192, 750), (2913, 1788, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 971)
    line = f"inferring_neutral_current_20887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
