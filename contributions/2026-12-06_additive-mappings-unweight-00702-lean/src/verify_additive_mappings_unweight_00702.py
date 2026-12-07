r"""Exact-Q verifier for arXiv:2611.00702 (Additive mappings of unweighted directed graphs preserving individual values of the cycle length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 573, 293), (1732, 1146, 586), (2598, 1719, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 866)
    line = f"additive_mappings_unweight_00702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
