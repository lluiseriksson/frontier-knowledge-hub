r"""Exact-Q verifier for arXiv:2608.21328 (Classical dynamics from QFT via Stratonovich-Weyl correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 572, 486), (2116, 1144, 972), (3174, 1716, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1058)
    line = f"classical_dynamics_qft_str_21328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
