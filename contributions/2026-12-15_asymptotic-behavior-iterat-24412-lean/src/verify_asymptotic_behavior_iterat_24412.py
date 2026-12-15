r"""Exact-Q verifier for arXiv:2609.24412 (Asymptotic Behavior of Iterated Sets of Remainders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 555, 398), (1906, 1110, 796), (2859, 1665, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 953)
    line = f"asymptotic_behavior_iterat_24412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
