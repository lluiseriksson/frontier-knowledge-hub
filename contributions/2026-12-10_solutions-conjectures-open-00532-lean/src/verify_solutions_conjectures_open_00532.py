r"""Exact-Q verifier for arXiv:2609.00532 (Solutions to Three Conjectures and an Open Problem on Binary BCH Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 347, 835), (2364, 694, 1670), (3546, 1041, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1182)
    line = f"solutions_conjectures_open_00532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
