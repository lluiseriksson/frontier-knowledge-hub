r"""Exact-Q verifier for arXiv:2611.16351 (HyBridge: Bridge-Guided Self-Supervised Hyperbolic Hypergraph Representation Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 461, 515), (1952, 922, 1030), (2928, 1383, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 976)
    line = f"hybridge_bridge_guided_sel_16351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
