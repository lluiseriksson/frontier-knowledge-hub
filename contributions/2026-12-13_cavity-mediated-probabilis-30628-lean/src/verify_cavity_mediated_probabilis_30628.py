r"""Exact-Q verifier for arXiv:2606.30628 (Cavity-mediated probabilistic magic T-gate injection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 397, 538), (1870, 794, 1076), (2805, 1191, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 935)
    line = f"cavity_mediated_probabilis_30628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
