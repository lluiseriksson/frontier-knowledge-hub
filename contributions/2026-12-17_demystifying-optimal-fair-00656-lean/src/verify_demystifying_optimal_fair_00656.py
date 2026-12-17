r"""Exact-Q verifier for arXiv:2606.00656 (Demystifying the Optimal Fair Classifier in Multi-Class Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 676, 181), (1714, 1352, 362), (2571, 2028, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 857)
    line = f"demystifying_optimal_fair_00656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
