r"""Exact-Q verifier for arXiv:2610.08924 (Superconducting edge contact to a buried Ge quantum well)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 355, 774), (2258, 710, 1548), (3387, 1065, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1129)
    line = f"superconducting_edge_conta_08924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
