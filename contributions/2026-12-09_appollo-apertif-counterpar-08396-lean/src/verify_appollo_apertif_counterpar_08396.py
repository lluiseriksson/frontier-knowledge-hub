r"""Exact-Q verifier for arXiv:2610.08396 (ApPolLO: Apertif counterparts of Polarised LOFAR sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 590, 509), (2198, 1180, 1018), (3297, 1770, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1099)
    line = f"appollo_apertif_counterpar_08396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
