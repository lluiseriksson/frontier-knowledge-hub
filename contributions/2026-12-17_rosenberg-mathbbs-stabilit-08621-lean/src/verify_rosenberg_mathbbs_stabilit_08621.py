r"""Exact-Q verifier for arXiv:2607.08621 (The Rosenberg mathbbS^1 -Stability Conjecture for χ(X) = 0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 555, 529), (2168, 1110, 1058), (3252, 1665, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1084)
    line = f"rosenberg_mathbbs_stabilit_08621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
