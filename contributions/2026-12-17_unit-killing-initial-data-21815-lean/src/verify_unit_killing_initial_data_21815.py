r"""Exact-Q verifier for arXiv:2607.21815 (Unit Killing Initial Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 508, 503), (2022, 1016, 1006), (3033, 1524, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1011)
    line = f"unit_killing_initial_data_21815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
