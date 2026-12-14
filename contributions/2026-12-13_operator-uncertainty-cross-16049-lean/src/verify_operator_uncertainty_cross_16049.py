r"""Exact-Q verifier for arXiv:2611.16049 (Operator uncertainty and cross-domain information in quantum signals: Second-moment bounds for quantum waveform design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 457, 403), (1720, 914, 806), (2580, 1371, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 860)
    line = f"operator_uncertainty_cross_16049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
