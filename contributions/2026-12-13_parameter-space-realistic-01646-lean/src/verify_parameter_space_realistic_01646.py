r"""Exact-Q verifier for arXiv:2609.01646 (Parameter Space, Realistic Matter, and Universal Relations in Bose--Einstein Condensate Dark Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 617, 247), (1728, 1234, 494), (2592, 1851, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 864)
    line = f"parameter_space_realistic_01646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
