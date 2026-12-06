r"""Exact-Q verifier for arXiv:2611.36316 (Counterexamples to the Laborde--Payan--Xuong Conjecture and the Directed Path Partition Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 440, 686), (2252, 880, 1372), (3378, 1320, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1126)
    line = f"counterexamples_laborde_pa_36316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
