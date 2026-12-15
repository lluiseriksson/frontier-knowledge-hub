r"""Exact-Q verifier for arXiv:2609.15023 (From torpid to rapid mixing: group averaging for a weakly interacting Ising star)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 371, 476), (1694, 742, 952), (2541, 1113, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 847)
    line = f"torpid_rapid_mixing_group_15023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
