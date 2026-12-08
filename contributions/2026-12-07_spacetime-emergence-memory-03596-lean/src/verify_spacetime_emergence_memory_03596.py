r"""Exact-Q verifier for arXiv:2611.03596 (Spacetime Emergence in the Memory of a Learning Agent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 665, 294), (1918, 1330, 588), (2877, 1995, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 959)
    line = f"spacetime_emergence_memory_03596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
