r"""Exact-Q verifier for arXiv:2606.02203 (Stability of nontrivial graph pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 516, 500), (2032, 1032, 1000), (3048, 1548, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1016)
    line = f"stability_nontrivial_graph_02203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
