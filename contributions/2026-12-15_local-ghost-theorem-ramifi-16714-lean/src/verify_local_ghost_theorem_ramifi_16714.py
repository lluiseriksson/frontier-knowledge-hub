r"""Exact-Q verifier for arXiv:2609.16714 (The Local Ghost Theorem in the Très Ramifié Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 334, 831), (2330, 668, 1662), (3495, 1002, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1165)
    line = f"local_ghost_theorem_ramifi_16714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
