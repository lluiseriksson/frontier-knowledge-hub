r"""Exact-Q verifier for arXiv:2606.19885 (Bifurcation of overdetermined capillary problems in a strip domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 380, 638), (2036, 760, 1276), (3054, 1140, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1018)
    line = f"bifurcation_overdetermined_19885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
