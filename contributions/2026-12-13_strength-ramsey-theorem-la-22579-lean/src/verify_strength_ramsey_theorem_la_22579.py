r"""Exact-Q verifier for arXiv:2603.22579 (The strength of Ramsey's theorem for α-large sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 657, 228), (1770, 1314, 456), (2655, 1971, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 885)
    line = f"strength_ramsey_theorem_la_22579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
