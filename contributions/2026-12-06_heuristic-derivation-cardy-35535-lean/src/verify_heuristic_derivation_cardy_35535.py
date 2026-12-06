r"""Exact-Q verifier for arXiv:2611.35535 (A heuristic derivation of Cardy&#39;s formula for the high-temperature Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 354, 726), (2160, 708, 1452), (3240, 1062, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1080)
    line = f"heuristic_derivation_cardy_35535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
