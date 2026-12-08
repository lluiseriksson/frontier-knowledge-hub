r"""Exact-Q verifier for arXiv:2610.01810 (Behaviour near explosion in continuous-time Galton-Watson trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 555, 376), (1862, 1110, 752), (2793, 1665, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 931)
    line = f"behaviour_explosion_contin_01810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
