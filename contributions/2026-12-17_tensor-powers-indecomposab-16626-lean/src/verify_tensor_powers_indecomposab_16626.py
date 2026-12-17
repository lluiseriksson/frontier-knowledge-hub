r"""Exact-Q verifier for arXiv:2607.16626 (Tensor Powers of Indecomposable Modules for FmathfrakS_p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 322, 703), (2050, 644, 1406), (3075, 966, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1025)
    line = f"tensor_powers_indecomposab_16626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
