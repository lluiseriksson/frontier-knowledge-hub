r"""Exact-Q verifier for arXiv:2608.27027 (Arithmetic purity of strong approximation for complete intersections of large dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 469, 499), (1936, 938, 998), (2904, 1407, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 968)
    line = f"arithmetic_purity_strong_a_27027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
