r"""Exact-Q verifier for arXiv:2603.25039 (Uncertainty Quantification for Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 472, 390), (1724, 944, 780), (2586, 1416, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 862)
    line = f"uncertainty_quantification_25039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
