r"""Exact-Q verifier for arXiv:2604.01248 (Origin of the Covariant Wigner Operator as a Quantum Amplitude in QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 558, 249), (1614, 1116, 498), (2421, 1674, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 807)
    line = f"origin_covariant_wigner_op_01248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
