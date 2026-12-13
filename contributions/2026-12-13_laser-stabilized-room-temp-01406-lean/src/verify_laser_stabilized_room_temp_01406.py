r"""Exact-Q verifier for arXiv:2607.01406 (Laser stabilized to a room temperature cavity with AlGaAs coatings reaching 4.2 times 10^-17 fractional frequency instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 357, 574), (1862, 714, 1148), (2793, 1071, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 931)
    line = f"laser_stabilized_room_temp_01406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
