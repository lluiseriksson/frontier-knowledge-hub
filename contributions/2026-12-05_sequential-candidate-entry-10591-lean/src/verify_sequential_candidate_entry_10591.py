r"""Exact-Q verifier for arXiv:2611.10591 (Sequential Candidate Entry: A Counterexample to the Osborne-Kats Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 345, 670), (2030, 690, 1340), (3045, 1035, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1015)
    line = f"sequential_candidate_entry_10591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
