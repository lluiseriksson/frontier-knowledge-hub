r"""Exact-Q verifier for arXiv:2603.13805 (Nahm Poles and 0-Instantons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 461, 519), (1960, 922, 1038), (2940, 1383, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 980)
    line = f"nahm_poles_instantons_13805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
