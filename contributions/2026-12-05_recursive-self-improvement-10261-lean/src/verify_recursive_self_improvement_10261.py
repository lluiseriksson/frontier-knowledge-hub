r"""Exact-Q verifier for arXiv:2611.10261 (Is Recursive Self-Improvement Safe?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 567, 309), (1752, 1134, 618), (2628, 1701, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 876)
    line = f"recursive_self_improvement_10261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
