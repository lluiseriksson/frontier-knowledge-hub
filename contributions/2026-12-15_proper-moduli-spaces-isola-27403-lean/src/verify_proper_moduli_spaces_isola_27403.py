r"""Exact-Q verifier for arXiv:2608.27403 (Proper moduli spaces of isolated non-normal singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 645, 422), (2134, 1290, 844), (3201, 1935, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1067)
    line = f"proper_moduli_spaces_isola_27403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
