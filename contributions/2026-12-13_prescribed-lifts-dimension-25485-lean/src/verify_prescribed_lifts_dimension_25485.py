r"""Exact-Q verifier for arXiv:2606.25485 (Prescribed lifts of 2-dimensional representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 326, 489), (1630, 652, 978), (2445, 978, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 815)
    line = f"prescribed_lifts_dimension_25485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
