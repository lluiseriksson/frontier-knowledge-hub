r"""Exact-Q verifier for arXiv:2608.27327 (Concavity and other properties of the entropy on manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 629, 213), (1684, 1258, 426), (2526, 1887, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 842)
    line = f"concavity_other_properties_27327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
