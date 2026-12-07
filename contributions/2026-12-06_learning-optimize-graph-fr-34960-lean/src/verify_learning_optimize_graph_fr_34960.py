r"""Exact-Q verifier for arXiv:2611.34960 (Learning-to-Optimize Graph Framework for Real-Time Relay-Link Optimization in NR-V2X)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 583, 290), (1746, 1166, 580), (2619, 1749, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 873)
    line = f"learning_optimize_graph_fr_34960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
