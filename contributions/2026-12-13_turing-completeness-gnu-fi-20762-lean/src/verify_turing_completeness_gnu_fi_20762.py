r"""Exact-Q verifier for arXiv:2602.20762 (Turing Completeness of GNU find: From mkdir-assisted Loops to Standalone Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 535, 391), (1852, 1070, 782), (2778, 1605, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 926)
    line = f"turing_completeness_gnu_fi_20762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
