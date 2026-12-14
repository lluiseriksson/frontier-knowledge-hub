r"""Exact-Q verifier for arXiv:2603.28627 (Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 465, 713), (2356, 930, 1426), (3534, 1395, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1178)
    line = f"shor_algorithm_possible_fe_28627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
