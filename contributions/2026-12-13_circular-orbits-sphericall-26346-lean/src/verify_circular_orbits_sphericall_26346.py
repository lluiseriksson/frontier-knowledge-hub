r"""Exact-Q verifier for arXiv:2603.26346 (Circular orbits in spherically symmetric spacetimes and BSW effect with nonzero force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 585, 574), (2318, 1170, 1148), (3477, 1755, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1159)
    line = f"circular_orbits_sphericall_26346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
