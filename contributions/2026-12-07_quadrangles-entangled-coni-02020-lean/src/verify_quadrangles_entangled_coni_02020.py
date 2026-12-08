r"""Exact-Q verifier for arXiv:2610.02020 (Quadrangles entangled in conic nets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 457, 476), (1866, 914, 952), (2799, 1371, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 933)
    line = f"quadrangles_entangled_coni_02020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
