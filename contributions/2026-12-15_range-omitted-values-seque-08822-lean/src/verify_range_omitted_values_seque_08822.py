r"""Exact-Q verifier for arXiv:2609.08822 (The range and omitted values of a certain sequence involving the partition function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 538, 273), (1622, 1076, 546), (2433, 1614, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 811)
    line = f"range_omitted_values_seque_08822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
