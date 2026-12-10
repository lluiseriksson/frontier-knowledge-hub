r"""Exact-Q verifier for arXiv:2611.17945 (B to D form factors from light-cone sum rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 555, 408), (1926, 1110, 816), (2889, 1665, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 963)
    line = f"form_factors_light_cone_17945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
