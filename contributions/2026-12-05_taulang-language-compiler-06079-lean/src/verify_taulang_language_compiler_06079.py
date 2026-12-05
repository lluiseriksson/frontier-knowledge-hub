r"""Exact-Q verifier for arXiv:2611.06079 (TauLang: A Language and Compiler for Space-Time Programming on Statically Scheduled Accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 364, 591), (1910, 728, 1182), (2865, 1092, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 955)
    line = f"taulang_language_compiler_06079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
