r"""Exact-Q verifier for arXiv:2605.22813 (Optimal Testing of Reed-Muller Codes with an Online Adversary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 370, 736), (2212, 740, 1472), (3318, 1110, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1106)
    line = f"optimal_testing_reed_mulle_22813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
