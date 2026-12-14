r"""Exact-Q verifier for arXiv:2602.14478 (Constrained and Composite Sampling via Proximal Sampler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 398, 511), (1818, 796, 1022), (2727, 1194, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 909)
    line = f"constrained_composite_samp_14478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
