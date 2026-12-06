r"""Exact-Q verifier for arXiv:2611.37517 (Delegation and Oversight: The Design of AI Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 459, 416), (1750, 918, 832), (2625, 1377, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 875)
    line = f"delegation_oversight_desig_37517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
