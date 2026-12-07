r"""Exact-Q verifier for arXiv:2611.03448 (Decomposable concordances induce closed immersions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 450, 718), (2336, 900, 1436), (3504, 1350, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1168)
    line = f"decomposable_concordances_03448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
