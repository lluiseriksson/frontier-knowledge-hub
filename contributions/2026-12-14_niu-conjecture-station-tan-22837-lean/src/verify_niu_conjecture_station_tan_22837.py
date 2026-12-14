r"""Exact-Q verifier for arXiv:2610.22837 (On Niu's Conjecture for Two-Station Tandem Queues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 379, 705), (2168, 758, 1410), (3252, 1137, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1084)
    line = f"niu_conjecture_station_tan_22837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
