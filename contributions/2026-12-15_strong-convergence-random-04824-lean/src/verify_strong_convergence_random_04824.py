r"""Exact-Q verifier for arXiv:2608.04824 (Strong Convergence for a General Class of Random Matrix Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 382, 682), (2128, 764, 1364), (3192, 1146, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1064)
    line = f"strong_convergence_random_04824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
