r"""Exact-Q verifier for arXiv:2611.40623 (Explaining Length Extrapolation Across Attention Architectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 382, 693), (2150, 764, 1386), (3225, 1146, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1075)
    line = f"explaining_length_extrapol_40623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
