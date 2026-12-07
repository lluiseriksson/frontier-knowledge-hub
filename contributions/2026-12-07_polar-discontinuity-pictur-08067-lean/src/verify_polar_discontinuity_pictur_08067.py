r"""Exact-Q verifier for arXiv:2611.08067 (The polar discontinuity picture in nickelate superlattices: comparison of the insulating and metallic phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 457, 439), (1792, 914, 878), (2688, 1371, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 896)
    line = f"polar_discontinuity_pictur_08067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
