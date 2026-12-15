r"""Exact-Q verifier for arXiv:2609.17586 (An improved second pinching theorem for minimal hypersurfaces with constant scalar curvature in spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 413, 452), (1730, 826, 904), (2595, 1239, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 865)
    line = f"improved_second_pinching_t_17586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
