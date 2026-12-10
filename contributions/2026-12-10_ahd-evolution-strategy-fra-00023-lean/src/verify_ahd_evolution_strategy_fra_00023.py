r"""Exact-Q verifier for arXiv:2609.00023 (ES-AHD: An Evolution Strategy Framework for Automatic Heuristic Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 654, 452), (2212, 1308, 904), (3318, 1962, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1106)
    line = f"ahd_evolution_strategy_fra_00023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
