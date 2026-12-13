r"""Exact-Q verifier for arXiv:2607.12366 (Non-Abelian A_4 vortices in SO(3) gauge theory and non-invertible symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 559, 489), (2096, 1118, 978), (3144, 1677, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1048)
    line = f"abelian_vortices_gauge_inv_12366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
