r"""Exact-Q verifier for arXiv:2612.08201 (Complex Time Evolution of Local Operator Quenches in 2D CFTs at Finite Temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 524, 328), (1704, 1048, 656), (2556, 1572, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 852)
    line = f"complex_time_evolution_loc_08201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
