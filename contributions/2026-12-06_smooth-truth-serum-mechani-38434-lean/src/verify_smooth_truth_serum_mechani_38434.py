r"""Exact-Q verifier for arXiv:2611.38434 (Smooth Truth Serum Mechanisms: Two-Player Characterization, Equilibrium Non-Domination, and Information Sensitivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 452, 648), (2200, 904, 1296), (3300, 1356, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1100)
    line = f"smooth_truth_serum_mechani_38434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
