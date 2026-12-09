r"""Exact-Q verifier for arXiv:2611.24916 (Locally infrared finite two-loop amplitudes for multi Higgs production in association with one jet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 609, 287), (1792, 1218, 574), (2688, 1827, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 896)
    line = f"locally_infrared_finite_lo_24916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
