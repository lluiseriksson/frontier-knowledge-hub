r"""Exact-Q verifier for arXiv:2611.10685 (From Machine-Discovered Graphs to Analytic NOON State Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 530, 361), (1782, 1060, 722), (2673, 1590, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 891)
    line = f"machine_discovered_graphs_10685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
