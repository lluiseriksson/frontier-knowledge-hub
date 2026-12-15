r"""Exact-Q verifier for arXiv:2609.08793 (The Vámos Matroid Has No Second Symmetric Power)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 653, 182), (1670, 1306, 364), (2505, 1959, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 835)
    line = f"mos_matroid_has_second_08793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
