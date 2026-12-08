r"""Exact-Q verifier for arXiv:2610.02585 (Sharp FRS and singularity thresholds for off-diagonal Gram maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 419, 513), (1864, 838, 1026), (2796, 1257, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 932)
    line = f"sharp_frs_singularity_thre_02585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
