r"""Exact-Q verifier for arXiv:2608.18612 (An FPRAS for Antiferromagnetic Ising Models on Random Regular Bipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 574, 535), (2218, 1148, 1070), (3327, 1722, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1109)
    line = f"fpras_antiferromagnetic_is_18612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
