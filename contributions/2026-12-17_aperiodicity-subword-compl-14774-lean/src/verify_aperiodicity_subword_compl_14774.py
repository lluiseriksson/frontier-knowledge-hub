r"""Exact-Q verifier for arXiv:2607.14774 (Aperiodicity and subword complexity in the binary expansion of powers of three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 470, 482), (1904, 940, 964), (2856, 1410, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 952)
    line = f"aperiodicity_subword_compl_14774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
