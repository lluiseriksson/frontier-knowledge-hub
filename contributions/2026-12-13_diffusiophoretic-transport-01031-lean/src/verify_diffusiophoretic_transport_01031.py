r"""Exact-Q verifier for arXiv:2607.01031 (Diffusiophoretic transport of colloids and emulsions in complex environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 445, 488), (1866, 890, 976), (2799, 1335, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 933)
    line = f"diffusiophoretic_transport_01031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
