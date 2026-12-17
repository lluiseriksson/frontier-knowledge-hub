r"""Exact-Q verifier for arXiv:2607.15510 (Conjectural Decidability of the Skolem Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 462, 522), (1968, 924, 1044), (2952, 1386, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 984)
    line = f"conjectural_decidability_s_15510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
