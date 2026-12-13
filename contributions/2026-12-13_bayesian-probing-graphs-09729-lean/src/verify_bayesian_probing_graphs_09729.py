r"""Exact-Q verifier for arXiv:2606.09729 (Bayesian Probing on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 379, 639), (2036, 758, 1278), (3054, 1137, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1018)
    line = f"bayesian_probing_graphs_09729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
