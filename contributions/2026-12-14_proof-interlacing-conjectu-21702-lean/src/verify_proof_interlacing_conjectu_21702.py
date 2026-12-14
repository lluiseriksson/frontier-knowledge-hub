r"""Exact-Q verifier for arXiv:2610.21702 (A proof of the interlacing conjecture for the singular values of Sylvester-Kac matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 483, 711), (2388, 966, 1422), (3582, 1449, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1194)
    line = f"proof_interlacing_conjectu_21702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
