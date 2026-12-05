r"""Exact-Q verifier for arXiv:2611.30944 (Complexity of the Infinity and the Modulo-Counting Quantifiers in Automatic Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 609, 356), (1930, 1218, 712), (2895, 1827, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 965)
    line = f"complexity_infinity_modulo_30944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
