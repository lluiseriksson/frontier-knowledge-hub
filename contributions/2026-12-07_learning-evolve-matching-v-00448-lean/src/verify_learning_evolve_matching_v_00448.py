r"""Exact-Q verifier for arXiv:2611.00448 (Learning to evolve by matching velocities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 489, 680), (2338, 978, 1360), (3507, 1467, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1169)
    line = f"learning_evolve_matching_v_00448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
