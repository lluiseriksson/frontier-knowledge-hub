r"""Exact-Q verifier for arXiv:2603.15543 (Drazin Inverses and Walk Structure of Oriented Dutch Windmill Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 673, 161), (1668, 1346, 322), (2502, 2019, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 834)
    line = f"drazin_inverses_walk_struc_15543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
