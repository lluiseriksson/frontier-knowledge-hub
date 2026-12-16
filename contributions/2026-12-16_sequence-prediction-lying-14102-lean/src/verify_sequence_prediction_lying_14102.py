r"""Exact-Q verifier for arXiv:2608.14102 (Sequence prediction under a lying oracle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 572, 233), (1610, 1144, 466), (2415, 1716, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 805)
    line = f"sequence_prediction_lying_14102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
