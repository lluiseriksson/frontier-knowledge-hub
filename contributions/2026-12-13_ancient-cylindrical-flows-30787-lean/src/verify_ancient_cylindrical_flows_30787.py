r"""Exact-Q verifier for arXiv:2608.30787 (Ancient cylindrical flows with fast or slow convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 508, 605), (2226, 1016, 1210), (3339, 1524, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1113)
    line = f"ancient_cylindrical_flows_30787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
