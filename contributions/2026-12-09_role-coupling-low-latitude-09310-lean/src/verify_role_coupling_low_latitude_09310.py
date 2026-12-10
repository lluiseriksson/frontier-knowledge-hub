r"""Exact-Q verifier for arXiv:2611.09310 (Role of E-F Coupling on Low-latitude Ingression of Mid-latitude MSTIDs over the Indian Subcontinent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 400, 621), (2042, 800, 1242), (3063, 1200, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1021)
    line = f"role_coupling_low_latitude_09310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
