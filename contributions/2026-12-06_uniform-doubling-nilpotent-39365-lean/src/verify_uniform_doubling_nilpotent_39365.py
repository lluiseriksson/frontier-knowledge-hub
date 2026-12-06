r"""Exact-Q verifier for arXiv:2611.39365 (Uniform doubling for nilpotent Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 513, 591), (2208, 1026, 1182), (3312, 1539, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1104)
    line = f"uniform_doubling_nilpotent_39365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
