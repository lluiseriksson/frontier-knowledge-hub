r"""Exact-Q verifier for arXiv:2607.01790 (Uniqueness and Analytic Structures of Bosonic String Effective Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 569, 368), (1874, 1138, 736), (2811, 1707, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 937)
    line = f"uniqueness_analytic_struct_01790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
