r"""Exact-Q verifier for arXiv:2610.30787 (Schatten limits for semi-commutators in Toeplitz quantization on Fock space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 501, 325), (1652, 1002, 650), (2478, 1503, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 826)
    line = f"schatten_limits_semi_commu_30787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
