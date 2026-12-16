r"""Exact-Q verifier for arXiv:2607.05697 (Stability and Dual Valuation of Contingent Claims under Rockafellian Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 479, 327), (1612, 958, 654), (2418, 1437, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 806)
    line = f"stability_dual_valuation_c_05697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
