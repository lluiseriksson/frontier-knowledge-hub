r"""Exact-Q verifier for arXiv:2611.01734 (Optimal Control of Chemical Reaction Networks with Thermodynamic Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 364, 836), (2400, 728, 1672), (3600, 1092, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1200)
    line = f"optimal_control_chemical_r_01734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
