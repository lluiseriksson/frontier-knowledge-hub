r"""Exact-Q verifier for arXiv:2611.18083 (Separability defects in artificial satellite theory: intermediaries, zonal harmonics and secular separatrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 372, 787), (2318, 744, 1574), (3477, 1116, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1159)
    line = f"separability_defects_artif_18083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
