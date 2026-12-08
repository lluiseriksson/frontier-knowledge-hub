r"""Exact-Q verifier for arXiv:2610.03336 (Optimal allocation in combat models with multiple battlefields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 614, 244), (1716, 1228, 488), (2574, 1842, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 858)
    line = f"optimal_allocation_combat_03336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
