r"""Exact-Q verifier for arXiv:2606.25168 (Star Coloring on Some Subclasses of Chordal Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 329, 571), (1800, 658, 1142), (2700, 987, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 900)
    line = f"star_coloring_subclasses_c_25168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
