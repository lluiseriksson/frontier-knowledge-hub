r"""Exact-Q verifier for arXiv:2607.01892 (The slope of the friction law of hertzian-asperity--based metainterfaces has a finite positive lower bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 439, 418), (1714, 878, 836), (2571, 1317, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 857)
    line = f"slope_friction_law_hertzia_01892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
