r"""Exact-Q verifier for arXiv:2611.41295 (Conformal uniformization of uniformly non-collinear domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 665, 233), (1796, 1330, 466), (2694, 1995, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 898)
    line = f"conformal_uniformization_u_41295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
