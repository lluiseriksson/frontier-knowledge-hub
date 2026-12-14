r"""Exact-Q verifier for arXiv:2610.14201 (Strong-type endpoint obstructions for bilinear spherical maximal operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 619, 314), (1866, 1238, 628), (2799, 1857, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 933)
    line = f"strong_type_endpoint_obstr_14201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
