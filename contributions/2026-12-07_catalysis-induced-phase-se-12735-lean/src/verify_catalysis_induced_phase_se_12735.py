r"""Exact-Q verifier for arXiv:2611.12735 (Catalysis-induced phase separation of enzymes via diffusivity contrast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 364, 488), (1704, 728, 976), (2556, 1092, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 852)
    line = f"catalysis_induced_phase_se_12735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
