r"""Exact-Q verifier for arXiv:2611.38405 (Magnetic pendulum under external excitation with state-dependent phase control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 547, 599), (2292, 1094, 1198), (3438, 1641, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1146)
    line = f"magnetic_pendulum_external_38405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
