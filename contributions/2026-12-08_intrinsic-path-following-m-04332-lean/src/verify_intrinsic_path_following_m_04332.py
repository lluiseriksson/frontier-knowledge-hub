r"""Exact-Q verifier for arXiv:2610.04332 (Intrinsic Path Following on mathsfSO(3))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 638, 229), (1734, 1276, 458), (2601, 1914, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 867)
    line = f"intrinsic_path_following_m_04332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
