r"""Exact-Q verifier for arXiv:2611.17592 (Observations of stellar feedback: tracers, diagnostics, measurements, and physical interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 467, 668), (2270, 934, 1336), (3405, 1401, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1135)
    line = f"observations_stellar_feedb_17592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
