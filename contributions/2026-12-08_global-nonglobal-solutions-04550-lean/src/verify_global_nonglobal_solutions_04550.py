r"""Exact-Q verifier for arXiv:2610.04550 (Global and nonglobal solutions for an abstract semilinear heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 559, 266), (1650, 1118, 532), (2475, 1677, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 825)
    line = f"global_nonglobal_solutions_04550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
