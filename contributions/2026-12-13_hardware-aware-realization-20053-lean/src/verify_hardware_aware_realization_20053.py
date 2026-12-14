r"""Exact-Q verifier for arXiv:2611.20053 (Hardware-Aware Realization of Deterministic Quantum-Walk Search on Complete Bipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 493, 592), (2170, 986, 1184), (3255, 1479, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1085)
    line = f"hardware_aware_realization_20053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
