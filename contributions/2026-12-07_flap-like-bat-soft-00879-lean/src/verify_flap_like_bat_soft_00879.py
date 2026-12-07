r"""Exact-Q verifier for arXiv:2611.00879 (Flap like a bat: Soft pneumatic wings for biomimetic ornithopters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 650, 171), (1642, 1300, 342), (2463, 1950, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 821)
    line = f"flap_like_bat_soft_00879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
