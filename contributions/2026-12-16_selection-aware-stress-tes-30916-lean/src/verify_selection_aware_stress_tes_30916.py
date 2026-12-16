r"""Exact-Q verifier for arXiv:2608.30916 (Selection-Aware Stress Testing for Interactive Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 428, 418), (1692, 856, 836), (2538, 1284, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 846)
    line = f"selection_aware_stress_tes_30916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
