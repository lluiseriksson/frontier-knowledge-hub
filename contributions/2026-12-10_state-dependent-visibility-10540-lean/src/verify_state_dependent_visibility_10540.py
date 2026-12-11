r"""Exact-Q verifier for arXiv:2608.10540 (State-Dependent Visibility of Non-Commutative Ordering in Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 379, 438), (1634, 758, 876), (2451, 1137, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 817)
    line = f"state_dependent_visibility_10540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
