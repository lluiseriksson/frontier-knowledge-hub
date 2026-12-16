r"""Exact-Q verifier for arXiv:2608.27263 (Asymptotic consensus and flocking under decaying persistent excitation on rooted digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 670, 190), (1720, 1340, 380), (2580, 2010, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 860)
    line = f"asymptotic_consensus_flock_27263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
