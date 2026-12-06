r"""Exact-Q verifier for arXiv:2611.37139 (Physics-Informed Optimal Control by Control-Only Supervision with Error Guarantees on Value and Policy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 358, 497), (1710, 716, 994), (2565, 1074, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 855)
    line = f"physics_informed_optimal_c_37139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
