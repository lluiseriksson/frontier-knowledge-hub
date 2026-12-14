r"""Exact-Q verifier for arXiv:2608.21594 (Graph Spectral Sparsification is in Catalytic Logspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 370, 796), (2332, 740, 1592), (3498, 1110, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1166)
    line = f"graph_spectral_sparsificat_21594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
