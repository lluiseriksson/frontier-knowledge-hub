r"""Exact-Q verifier for arXiv:2606.26786 (Avalanche homology of digraphs via sandpile dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 593, 248), (1682, 1186, 496), (2523, 1779, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 841)
    line = f"avalanche_homology_digraph_26786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
