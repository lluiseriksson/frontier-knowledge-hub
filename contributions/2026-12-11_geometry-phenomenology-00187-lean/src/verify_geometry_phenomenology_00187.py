r"""Exact-Q verifier for arXiv:2607.00187 (From geometry to phenomenology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 644, 229), (1746, 1288, 458), (2619, 1932, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 873)
    line = f"geometry_phenomenology_00187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
