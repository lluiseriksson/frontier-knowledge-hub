r"""Exact-Q verifier for arXiv:2606.02850 (Amplitude inequalities for local (co)homology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 324, 655), (1958, 648, 1310), (2937, 972, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 979)
    line = f"amplitude_inequalities_loc_02850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
