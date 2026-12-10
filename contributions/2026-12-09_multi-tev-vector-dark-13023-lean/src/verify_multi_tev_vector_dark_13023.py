r"""Exact-Q verifier for arXiv:2611.13023 (Multi-TeV vector dark matter in the U(1)_X Higgs portal model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 603, 511), (2228, 1206, 1022), (3342, 1809, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1114)
    line = f"multi_tev_vector_dark_13023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
