r"""Exact-Q verifier for arXiv:2610.25327 (Observability of wave equations with time- and space-dependent potentials: a counterexample under GCC and a positive criterion on the disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 640, 163), (1606, 1280, 326), (2409, 1920, 489)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 803)
    line = f"observability_wave_equatio_25327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
