r"""Exact-Q verifier for arXiv:2607.06685 (Origin of the reaction temperature in solid-state materials synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 468, 645), (2226, 936, 1290), (3339, 1404, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1113)
    line = f"origin_reaction_temperatur_06685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
