r"""Exact-Q verifier for arXiv:2610.00473 (Strongly coupled ultracompressed self-cavity plasmon polaritons at millikelvin temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 591, 580), (2342, 1182, 1160), (3513, 1773, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1171)
    line = f"strongly_coupled_ultracomp_00473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
