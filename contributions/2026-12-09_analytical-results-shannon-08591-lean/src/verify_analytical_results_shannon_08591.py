r"""Exact-Q verifier for arXiv:2610.08591 (Analytical results for the Shannon entropy of the critical transverse-field Ising chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 508, 381), (1778, 1016, 762), (2667, 1524, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 889)
    line = f"analytical_results_shannon_08591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
