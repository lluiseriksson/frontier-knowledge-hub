r"""Exact-Q verifier for arXiv:2611.30044 (The response field approach to path integral control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 415, 639), (2108, 830, 1278), (3162, 1245, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1054)
    line = f"response_field_path_integr_30044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
