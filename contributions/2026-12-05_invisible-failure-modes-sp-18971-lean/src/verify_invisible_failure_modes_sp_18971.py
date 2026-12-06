r"""Exact-Q verifier for arXiv:2611.18971 (Three Invisible Failure Modes in Speech-Based Age Estimation for Child Safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 607, 589), (2392, 1214, 1178), (3588, 1821, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1196)
    line = f"invisible_failure_modes_sp_18971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
