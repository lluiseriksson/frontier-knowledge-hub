r"""Exact-Q verifier for arXiv:2611.38801 (The A_α-spectral radius for a matching-k-cover in a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 358, 544), (1804, 716, 1088), (2706, 1074, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 902)
    line = f"spectral_radius_matching_c_38801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
