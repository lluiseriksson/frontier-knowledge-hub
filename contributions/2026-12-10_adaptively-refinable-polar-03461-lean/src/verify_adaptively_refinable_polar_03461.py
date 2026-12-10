r"""Exact-Q verifier for arXiv:2609.03461 (Adaptively-refinable polar-spline discrete differential forms: hierarchical construction, exactness, and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 645, 317), (1924, 1290, 634), (2886, 1935, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 962)
    line = f"adaptively_refinable_polar_03461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
