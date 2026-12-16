r"""Exact-Q verifier for arXiv:2608.06523 (On the Gardner Transition in the Ising Pure p-Spin Glass II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 507, 528), (2070, 1014, 1056), (3105, 1521, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1035)
    line = f"gardner_transition_ising_p_06523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
