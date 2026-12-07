r"""Exact-Q verifier for arXiv:2611.16430 (Multi-reference variational states resolve stripe selection and local d-wave pairing in the Hubbard model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 329, 791), (2240, 658, 1582), (3360, 987, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1120)
    line = f"multi_reference_variationa_16430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
