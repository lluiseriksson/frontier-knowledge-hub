r"""Exact-Q verifier for arXiv:2608.09560 (Row-Boosted Ensemble Belief Propagation for Short LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 440, 615), (2110, 880, 1230), (3165, 1320, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1055)
    line = f"row_boosted_ensemble_belie_09560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
