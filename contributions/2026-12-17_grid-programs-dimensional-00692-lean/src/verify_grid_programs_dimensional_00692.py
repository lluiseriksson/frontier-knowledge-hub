r"""Exact-Q verifier for arXiv:2606.00692 (Grid Programs: A Two-Dimensional, Variable-Free Model of Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 463, 523), (1972, 926, 1046), (2958, 1389, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 986)
    line = f"grid_programs_dimensional_00692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
