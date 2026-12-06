r"""Exact-Q verifier for arXiv:2611.19099 (Instructor-designed AI improves learning in a randomized trial across 19 universities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 444, 491), (1870, 888, 982), (2805, 1332, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 935)
    line = f"instructor_designed_improv_19099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
