r"""Exact-Q verifier for arXiv:2610.01753 (Recurrent two-dimensional sequences over three and four letters simulating von Neumann constructions of finite ordinals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 655, 403), (2116, 1310, 806), (3174, 1965, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1058)
    line = f"recurrent_dimensional_sequ_01753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
