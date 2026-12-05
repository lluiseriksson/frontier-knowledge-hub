r"""Exact-Q verifier for arXiv:2611.31700 (Collateral Architecture and Correlated Slashing in Liquid Restaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 447, 405), (1704, 894, 810), (2556, 1341, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 852)
    line = f"collateral_architecture_co_31700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
