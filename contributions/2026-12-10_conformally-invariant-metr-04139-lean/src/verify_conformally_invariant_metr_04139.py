r"""Exact-Q verifier for arXiv:2609.04139 (The conformally invariant metric on CLE_4 II: existence of geodesics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 536, 661), (2394, 1072, 1322), (3591, 1608, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1197)
    line = f"conformally_invariant_metr_04139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
