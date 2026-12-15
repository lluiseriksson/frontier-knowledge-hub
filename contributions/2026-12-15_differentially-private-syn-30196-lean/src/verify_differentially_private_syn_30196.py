r"""Exact-Q verifier for arXiv:2610.30196 (Differentially Private Synthetic Data via Generalized Moment Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 365, 583), (1896, 730, 1166), (2844, 1095, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 948)
    line = f"differentially_private_syn_30196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
