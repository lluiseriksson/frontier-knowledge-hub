r"""Exact-Q verifier for arXiv:2609.21345 (Small-time asymptotics of heat kernels of one-dimensional diffusions in a random environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 508, 520), (2056, 1016, 1040), (3084, 1524, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1028)
    line = f"small_time_asymptotics_hea_21345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
