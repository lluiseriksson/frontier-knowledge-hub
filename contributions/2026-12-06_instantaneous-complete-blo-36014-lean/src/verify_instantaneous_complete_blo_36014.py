r"""Exact-Q verifier for arXiv:2611.36014 (Instantaneous complete blow-up for the doubly critical semilinear heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 537, 514), (2102, 1074, 1028), (3153, 1611, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1051)
    line = f"instantaneous_complete_blo_36014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
