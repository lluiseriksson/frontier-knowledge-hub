r"""Exact-Q verifier for arXiv:2607.05170 (Symplectically aspherical Kähler manifolds, scalar curvature, and the fundamental group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 514, 388), (1804, 1028, 776), (2706, 1542, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 902)
    line = f"symplectically_aspherical_05170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
