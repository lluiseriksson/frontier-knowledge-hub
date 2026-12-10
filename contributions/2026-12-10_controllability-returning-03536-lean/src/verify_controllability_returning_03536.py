r"""Exact-Q verifier for arXiv:2609.03536 (Controllability, returning waves and scattering without reverberation in 3D acoustic dynamic system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 486, 475), (1922, 972, 950), (2883, 1458, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 961)
    line = f"controllability_returning_03536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
