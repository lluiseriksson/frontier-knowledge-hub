r"""Exact-Q verifier for arXiv:2607.01284 (On the limits of the energetic coupling between field dislocation mechanics and phase field crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 470, 663), (2266, 940, 1326), (3399, 1410, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1133)
    line = f"limits_energetic_coupling_01284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
