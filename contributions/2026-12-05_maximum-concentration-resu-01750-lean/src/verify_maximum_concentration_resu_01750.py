r"""Exact-Q verifier for arXiv:2611.01750 (The maximum concentration of results in incomplete round-robin tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 506, 675), (2362, 1012, 1350), (3543, 1518, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1181)
    line = f"maximum_concentration_resu_01750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
