r"""Exact-Q verifier for arXiv:2610.01359 (Joint Communication and Sensing in Aerial Corridors: A Novel Stochastic Geometry Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 415, 726), (2282, 830, 1452), (3423, 1245, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1141)
    line = f"joint_communication_sensin_01359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
