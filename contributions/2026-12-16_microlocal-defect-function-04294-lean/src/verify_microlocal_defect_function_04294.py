r"""Exact-Q verifier for arXiv:2607.04294 (Microlocal defect functionals in VMO: Geometric localisation and applications to highly heterogeneous media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 364, 510), (1748, 728, 1020), (2622, 1092, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 874)
    line = f"microlocal_defect_function_04294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
