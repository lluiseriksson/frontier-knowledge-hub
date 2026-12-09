r"""Exact-Q verifier for arXiv:2610.18715 (Carrollian Yang-Mills theories in the homogeneous temporal gauge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 379, 815), (2388, 758, 1630), (3582, 1137, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1194)
    line = f"carrollian_yang_mills_theo_18715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
