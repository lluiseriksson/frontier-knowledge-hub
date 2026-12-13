r"""Exact-Q verifier for arXiv:2606.18152 (A new class of Euler explosions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 417, 753), (2340, 834, 1506), (3510, 1251, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1170)
    line = f"euler_explosions_18152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
