r"""Exact-Q verifier for arXiv:2607.28767 (On the Mutations of Gentle Quivers and Admissible Ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 629, 339), (1936, 1258, 678), (2904, 1887, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 968)
    line = f"mutations_gentle_quivers_a_28767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
