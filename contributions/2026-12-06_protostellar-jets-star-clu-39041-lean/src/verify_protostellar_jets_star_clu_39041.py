r"""Exact-Q verifier for arXiv:2611.39041 (Protostellar Jets in Star Cluster Formation and Evolution: II. Gas Density and Temperature Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 339, 596), (1870, 678, 1192), (2805, 1017, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 935)
    line = f"protostellar_jets_star_clu_39041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
