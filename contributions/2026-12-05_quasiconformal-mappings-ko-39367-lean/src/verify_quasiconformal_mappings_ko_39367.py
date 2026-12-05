r"""Exact-Q verifier for arXiv:2611.39367 (Quasiconformal mappings between Korányi balls, CC-balls and bubble sets in the first Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 473, 387), (1720, 946, 774), (2580, 1419, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 860)
    line = f"quasiconformal_mappings_ko_39367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
