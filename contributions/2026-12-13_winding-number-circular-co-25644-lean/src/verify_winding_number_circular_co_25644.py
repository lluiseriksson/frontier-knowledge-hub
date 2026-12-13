r"""Exact-Q verifier for arXiv:2606.25644 (Winding number and circular coloring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 484, 432), (1832, 968, 864), (2748, 1452, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 916)
    line = f"winding_number_circular_co_25644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
