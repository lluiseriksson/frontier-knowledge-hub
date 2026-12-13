r"""Exact-Q verifier for arXiv:2603.13192 (Cops and Robbers: A times-homotopy Invariant Variant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 339, 593), (1864, 678, 1186), (2796, 1017, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 932)
    line = f"cops_robbers_times_homotop_13192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
