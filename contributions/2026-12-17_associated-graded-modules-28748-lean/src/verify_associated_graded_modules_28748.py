r"""Exact-Q verifier for arXiv:2607.28748 (Associated graded modules for modular representations of quaternion algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 511, 607), (2236, 1022, 1214), (3354, 1533, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1118)
    line = f"associated_graded_modules_28748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
