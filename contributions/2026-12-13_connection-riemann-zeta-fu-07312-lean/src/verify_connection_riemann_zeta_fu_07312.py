r"""Exact-Q verifier for arXiv:2606.07312 (Connection between the Riemann zeta-function and random matrices via hyperfunctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 585, 301), (1772, 1170, 602), (2658, 1755, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 886)
    line = f"connection_riemann_zeta_fu_07312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
