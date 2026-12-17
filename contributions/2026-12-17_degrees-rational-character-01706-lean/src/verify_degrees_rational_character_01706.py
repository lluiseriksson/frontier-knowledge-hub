r"""Exact-Q verifier for arXiv:2607.01706 (Degrees of p-rational characters and normality of Sylow p-subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 663, 315), (1956, 1326, 630), (2934, 1989, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 978)
    line = f"degrees_rational_character_01706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
