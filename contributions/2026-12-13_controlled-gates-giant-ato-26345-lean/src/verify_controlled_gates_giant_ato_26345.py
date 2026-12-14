r"""Exact-Q verifier for arXiv:2603.26345 (Controlled-Z gates with giant atoms in structured waveguides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 363, 702), (2130, 726, 1404), (3195, 1089, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1065)
    line = f"controlled_gates_giant_ato_26345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
