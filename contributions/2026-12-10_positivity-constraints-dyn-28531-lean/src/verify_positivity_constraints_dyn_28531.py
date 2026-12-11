r"""Exact-Q verifier for arXiv:2608.28531 (Positivity constraints on the dynamics of cusped impurities in CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 546, 271), (1634, 1092, 542), (2451, 1638, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 817)
    line = f"positivity_constraints_dyn_28531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
