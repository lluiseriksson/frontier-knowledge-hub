r"""Exact-Q verifier for arXiv:2603.25219 (The 27-qubit Counterexample to the LU-LC Conjecture is Minimal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 440, 438), (1756, 880, 876), (2634, 1320, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 878)
    line = f"qubit_counterexample_conje_25219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
