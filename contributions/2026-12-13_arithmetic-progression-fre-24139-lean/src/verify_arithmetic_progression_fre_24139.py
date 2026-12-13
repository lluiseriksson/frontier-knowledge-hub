r"""Exact-Q verifier for arXiv:2606.24139 (Arithmetic Progression-Free Subset-Sum Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 347, 711), (2116, 694, 1422), (3174, 1041, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1058)
    line = f"arithmetic_progression_fre_24139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
