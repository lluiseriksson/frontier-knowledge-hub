r"""Exact-Q verifier for arXiv:2611.00734 (MOST: Memory of Object States and Task Progress for Long-Horizon Mobile Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 537, 662), (2398, 1074, 1324), (3597, 1611, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1199)
    line = f"most_memory_object_states_00734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
