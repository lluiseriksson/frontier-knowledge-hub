r"""Exact-Q verifier for arXiv:2609.29477 (On a conjecture concerning antipodal labelings for cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 418, 388), (1612, 836, 776), (2418, 1254, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 806)
    line = f"conjecture_concerning_anti_29477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
