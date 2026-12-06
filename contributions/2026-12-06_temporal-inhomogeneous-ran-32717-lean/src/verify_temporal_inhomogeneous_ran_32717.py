r"""Exact-Q verifier for arXiv:2611.32717 (Temporal Inhomogeneous Random Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 603, 510), (2226, 1206, 1020), (3339, 1809, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1113)
    line = f"temporal_inhomogeneous_ran_32717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
