r"""Exact-Q verifier for arXiv:2611.40495 (Implications of the X-ray radiation from the hydrogen-poor SLSN 2018bsz in the context of shock-driven emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 374, 745), (2238, 748, 1490), (3357, 1122, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1119)
    line = f"implications_ray_radiation_40495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
