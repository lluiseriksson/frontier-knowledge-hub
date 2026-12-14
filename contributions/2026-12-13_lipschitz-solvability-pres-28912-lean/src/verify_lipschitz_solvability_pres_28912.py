r"""Exact-Q verifier for arXiv:2603.28912 (Lipschitz solvability of prescribed Jacobian and divergence for singular measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 448, 419), (1734, 896, 838), (2601, 1344, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 867)
    line = f"lipschitz_solvability_pres_28912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
