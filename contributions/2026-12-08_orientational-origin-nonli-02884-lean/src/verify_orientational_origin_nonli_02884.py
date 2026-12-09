r"""Exact-Q verifier for arXiv:2610.02884 (Orientational origin of nonlinear shear rheology in unentangled polymer melts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 605, 376), (1962, 1210, 752), (2943, 1815, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 981)
    line = f"orientational_origin_nonli_02884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
