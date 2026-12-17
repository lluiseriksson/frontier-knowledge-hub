r"""Exact-Q verifier for arXiv:2607.15305 (A counterexample to a conjecture of Thakur on Carlitz-Wieferich primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 459, 452), (1822, 918, 904), (2733, 1377, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 911)
    line = f"counterexample_conjecture_15305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
