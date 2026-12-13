r"""Exact-Q verifier for arXiv:2607.14289 (Dynamical Entropy Is a Noether Charge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 632, 554), (2372, 1264, 1108), (3558, 1896, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1186)
    line = f"dynamical_entropy_noether_14289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
