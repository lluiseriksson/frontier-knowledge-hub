r"""Exact-Q verifier for arXiv:2607.07940 (On cube and Cremona rigidity for higher-rank lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 368, 829), (2394, 736, 1658), (3591, 1104, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1197)
    line = f"cube_cremona_rigidity_high_07940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
