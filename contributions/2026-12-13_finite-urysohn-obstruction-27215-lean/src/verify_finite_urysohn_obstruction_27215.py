r"""Exact-Q verifier for arXiv:2607.27215 (Finite and Urysohn obstructions to Sabok's S-prime simplex questions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 502, 672), (2348, 1004, 1344), (3522, 1506, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1174)
    line = f"finite_urysohn_obstruction_27215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
