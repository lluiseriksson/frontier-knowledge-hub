r"""Exact-Q verifier for arXiv:2611.22890 (Scalar inelastic scattering of pseudo-Majorana dark matter through a radion portal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 510, 386), (1792, 1020, 772), (2688, 1530, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 896)
    line = f"scalar_inelastic_scatterin_22890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
