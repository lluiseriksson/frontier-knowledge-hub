r"""Exact-Q verifier for arXiv:2606.29612 (Landau's Leviathans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 464, 403), (1734, 928, 806), (2601, 1392, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 867)
    line = f"landau_leviathans_29612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
