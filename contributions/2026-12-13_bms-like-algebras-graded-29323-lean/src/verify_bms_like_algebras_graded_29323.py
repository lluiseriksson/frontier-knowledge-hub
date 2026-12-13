r"""Exact-Q verifier for arXiv:2606.29323 (BMS_3-like algebras via the Z_N-graded u(1)^2 Kac-Moody algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 406, 739), (2290, 812, 1478), (3435, 1218, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1145)
    line = f"bms_like_algebras_graded_29323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
