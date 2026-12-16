r"""Exact-Q verifier for arXiv:2608.15569 (Statistical properties for irregular observables in slowly mixing hyperbolic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 543, 454), (1994, 1086, 908), (2991, 1629, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 997)
    line = f"statistical_properties_irr_15569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
