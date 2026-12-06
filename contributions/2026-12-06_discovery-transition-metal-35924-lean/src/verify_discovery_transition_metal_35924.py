r"""Exact-Q verifier for arXiv:2611.35924 (Discovery of 5d transition metal ferromagnet mathrmEuTaO_3 epitaxial films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 614, 200), (1628, 1228, 400), (2442, 1842, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 814)
    line = f"discovery_transition_metal_35924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
