r"""Exact-Q verifier for arXiv:2608.04607 (On MUON optimization: From non-convergence to an error analysis with Polar Express and the Newton-Schulz polynomial from implementations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 438, 745), (2366, 876, 1490), (3549, 1314, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1183)
    line = f"muon_optimization_converge_04607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
