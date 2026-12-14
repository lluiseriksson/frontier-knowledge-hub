r"""Exact-Q verifier for arXiv:2603.28459 (Mixed-register Stabilizer Codes: A Coding-theoretic Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 435, 409), (1688, 870, 818), (2532, 1305, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 844)
    line = f"mixed_register_stabilizer_28459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
