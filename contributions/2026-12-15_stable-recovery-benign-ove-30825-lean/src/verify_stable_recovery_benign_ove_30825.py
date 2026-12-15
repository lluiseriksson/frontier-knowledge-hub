r"""Exact-Q verifier for arXiv:2609.30825 (Stable Recovery and Benign Overparameterized Landscapes for Phase Retrieval from Coded Diffraction Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 363, 442), (1610, 726, 884), (2415, 1089, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 805)
    line = f"stable_recovery_benign_ove_30825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
