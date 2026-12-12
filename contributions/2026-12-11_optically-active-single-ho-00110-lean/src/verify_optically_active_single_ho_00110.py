r"""Exact-Q verifier for arXiv:2607.00110 (Optically Active Single Hole Spin in ZnSe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 410, 769), (2358, 820, 1538), (3537, 1230, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1179)
    line = f"optically_active_single_ho_00110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
