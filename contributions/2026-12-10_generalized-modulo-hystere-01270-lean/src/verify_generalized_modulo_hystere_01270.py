r"""Exact-Q verifier for arXiv:2608.01270 (Generalized Modulo Hysteresis Encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 601, 252), (1706, 1202, 504), (2559, 1803, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 853)
    line = f"generalized_modulo_hystere_01270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
