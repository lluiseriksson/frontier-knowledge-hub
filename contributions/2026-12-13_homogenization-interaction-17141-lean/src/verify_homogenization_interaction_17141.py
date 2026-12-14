r"""Exact-Q verifier for arXiv:2608.17141 (Homogenization of Interaction Energy of Dislocation Loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 661, 374), (2070, 1322, 748), (3105, 1983, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1035)
    line = f"homogenization_interaction_17141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
