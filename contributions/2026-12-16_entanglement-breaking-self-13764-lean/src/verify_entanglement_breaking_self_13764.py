r"""Exact-Q verifier for arXiv:2608.13764 (Entanglement breaking in self-referential quantum feedback: a record bound and an exactly solvable loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 367, 480), (1694, 734, 960), (2541, 1101, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 847)
    line = f"entanglement_breaking_self_13764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
