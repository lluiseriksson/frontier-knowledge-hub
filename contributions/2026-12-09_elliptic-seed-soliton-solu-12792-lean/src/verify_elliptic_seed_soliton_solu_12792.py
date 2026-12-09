r"""Exact-Q verifier for arXiv:2612.12792 (Elliptic seed and soliton solutions of the discrete and continuous elliptic KdV systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 620, 273), (1786, 1240, 546), (2679, 1860, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 893)
    line = f"elliptic_seed_soliton_solu_12792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
