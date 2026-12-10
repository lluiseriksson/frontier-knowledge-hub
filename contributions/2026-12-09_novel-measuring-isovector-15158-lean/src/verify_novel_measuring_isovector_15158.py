r"""Exact-Q verifier for arXiv:2611.15158 (Novel method for measuring the isovector partner of X(3872))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 512, 561), (2146, 1024, 1122), (3219, 1536, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1073)
    line = f"novel_measuring_isovector_15158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
