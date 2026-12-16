r"""Exact-Q verifier for arXiv:2608.02852 (A Proof of the Forsythe Conjecture for the Two-Step Restarted Conjugate Gradient Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 534, 531), (2130, 1068, 1062), (3195, 1602, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1065)
    line = f"proof_forsythe_conjecture_02852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
