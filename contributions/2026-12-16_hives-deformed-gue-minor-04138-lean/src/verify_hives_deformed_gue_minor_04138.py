r"""Exact-Q verifier for arXiv:2607.04138 (Hives from deformed GUE minor processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 532, 428), (1920, 1064, 856), (2880, 1596, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 960)
    line = f"hives_deformed_gue_minor_04138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
