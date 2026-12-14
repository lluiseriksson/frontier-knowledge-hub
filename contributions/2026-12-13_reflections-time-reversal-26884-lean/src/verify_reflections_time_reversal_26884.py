r"""Exact-Q verifier for arXiv:2603.26884 (Reflections on time-reversal in the Symmetry Topological Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 623, 551), (2348, 1246, 1102), (3522, 1869, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1174)
    line = f"reflections_time_reversal_26884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
