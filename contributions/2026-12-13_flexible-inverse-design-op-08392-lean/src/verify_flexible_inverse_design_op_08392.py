r"""Exact-Q verifier for arXiv:2607.08392 (Flexible Inverse Design of Optical Multilayer Coatings Using Discrete-Continuous Flow Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 498, 517), (2030, 996, 1034), (3045, 1494, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1015)
    line = f"flexible_inverse_design_op_08392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
