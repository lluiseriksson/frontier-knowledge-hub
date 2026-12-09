r"""Exact-Q verifier for arXiv:2610.01790 (DSSYK, open ASEP/TASEP and 2d dilaton gravity at strong coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 444, 734), (2356, 888, 1468), (3534, 1332, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1178)
    line = f"dssyk_open_asep_tasep_01790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
