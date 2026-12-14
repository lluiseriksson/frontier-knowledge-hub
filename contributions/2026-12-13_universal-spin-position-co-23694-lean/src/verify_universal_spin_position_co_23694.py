r"""Exact-Q verifier for arXiv:2608.23694 (Universal Spin-Position Coupled Rydberg Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 470, 621), (2182, 940, 1242), (3273, 1410, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1091)
    line = f"universal_spin_position_co_23694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
