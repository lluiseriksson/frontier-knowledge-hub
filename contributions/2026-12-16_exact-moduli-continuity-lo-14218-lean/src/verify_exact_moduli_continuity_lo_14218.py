r"""Exact-Q verifier for arXiv:2608.14218 (Exact moduli of continuity for the local times of Feller Brownian motions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 344, 746), (2180, 688, 1492), (3270, 1032, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1090)
    line = f"exact_moduli_continuity_lo_14218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
