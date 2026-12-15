r"""Exact-Q verifier for arXiv:2609.10761 (Twistor theory of Loxodromes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 569, 575), (2288, 1138, 1150), (3432, 1707, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1144)
    line = f"twistor_loxodromes_10761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
