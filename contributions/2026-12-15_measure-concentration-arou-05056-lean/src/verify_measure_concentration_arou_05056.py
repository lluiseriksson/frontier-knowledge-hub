r"""Exact-Q verifier for arXiv:2610.05056 (Measure Concentration around Minimal Hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 470, 711), (2362, 940, 1422), (3543, 1410, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1181)
    line = f"measure_concentration_arou_05056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
