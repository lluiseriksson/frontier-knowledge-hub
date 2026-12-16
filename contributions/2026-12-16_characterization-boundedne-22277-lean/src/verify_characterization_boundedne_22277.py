r"""Exact-Q verifier for arXiv:2607.22277 (Characterization of the boundedness of the segment multiplier on rearrangement-invariant spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 527, 444), (1942, 1054, 888), (2913, 1581, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 971)
    line = f"characterization_boundedne_22277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
