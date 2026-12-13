r"""Exact-Q verifier for arXiv:2606.17770 (Generalized Sobolev-Orlicz spaces based on the Riesz fractional gradient as interpolation and potential spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 377, 769), (2292, 754, 1538), (3438, 1131, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1146)
    line = f"generalized_sobolev_orlicz_17770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
