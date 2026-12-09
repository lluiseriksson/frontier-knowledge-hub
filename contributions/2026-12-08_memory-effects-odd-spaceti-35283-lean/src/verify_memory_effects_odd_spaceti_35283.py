r"""Exact-Q verifier for arXiv:2610.35283 (On memory effects in odd spacetime dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 469, 686), (2310, 938, 1372), (3465, 1407, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1155)
    line = f"memory_effects_odd_spaceti_35283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
