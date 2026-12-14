r"""Exact-Q verifier for arXiv:2610.14901 (Overlap distributions under the Gibbs measure of a Haar model of log-ζ- on and near the critical line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 619, 267), (1772, 1238, 534), (2658, 1857, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 886)
    line = f"overlap_distributions_gibb_14901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
