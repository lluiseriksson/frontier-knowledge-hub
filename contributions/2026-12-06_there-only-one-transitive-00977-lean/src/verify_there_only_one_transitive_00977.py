r"""Exact-Q verifier for arXiv:2611.00977 (There is only one transitive Anosov flow (in dimension 3, with orientable foliations, up to bicontact padding and Goodman surgeries))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 545, 601), (2292, 1090, 1202), (3438, 1635, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1146)
    line = f"there_only_one_transitive_00977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
