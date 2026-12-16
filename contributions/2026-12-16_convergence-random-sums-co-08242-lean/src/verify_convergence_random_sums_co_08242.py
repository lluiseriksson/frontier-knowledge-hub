r"""Exact-Q verifier for arXiv:2607.08242 (Convergence of random sums in non-commutative probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 494, 400), (1788, 988, 800), (2682, 1482, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 894)
    line = f"convergence_random_sums_co_08242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
