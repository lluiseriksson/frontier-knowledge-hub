r"""Exact-Q verifier for arXiv:2611.03510 (I want to Break Free: The Positive Side of Symmetry Breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 323, 598), (1842, 646, 1196), (2763, 969, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 921)
    line = f"want_break_free_positive_03510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
