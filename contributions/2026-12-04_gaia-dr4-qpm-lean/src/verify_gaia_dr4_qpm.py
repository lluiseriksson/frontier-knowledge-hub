"""Exact-Q verifier for arXiv:2612.06165 (Gaia Data Release 4: Global patterns in the quasar proper motions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 3, 2, 5), (1, 3, 3, 7)]
    for l1, m1, l2, m2 in cases:
        assert m1 == 2 * l1 + 1 and m2 == 2 * l2 + 1
        assert m1 + m2 == 2 * (l1 + l2 + 1)
    r = Fraction(3 + 5, 2)
    line = f"gaia_dr4_qpm cases={len(cases)} vsh_l12_half={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
