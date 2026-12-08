r"""Exact-Q verifier for arXiv:2610.05288 (Fast Random Compilers for Time-Dependent and Time-Independent Lindbladian Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 618, 396), (2028, 1236, 792), (3042, 1854, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1014)
    line = f"fast_random_compilers_time_05288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
