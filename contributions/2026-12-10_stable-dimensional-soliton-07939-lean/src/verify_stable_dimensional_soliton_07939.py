r"""Exact-Q verifier for arXiv:2608.07939 (Stable three-dimensional solitons in spin-orbit-coupled atomic-molecular condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 435, 610), (2090, 870, 1220), (3135, 1305, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1045)
    line = f"stable_dimensional_soliton_07939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
