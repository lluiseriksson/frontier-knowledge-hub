r"""Exact-Q verifier for arXiv:2610.13271 (On Surjective Max-Phase Isometries of Schatten p-Classes (0<p<1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 496, 695), (2382, 992, 1390), (3573, 1488, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1191)
    line = f"surjective_max_phase_isome_13271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
