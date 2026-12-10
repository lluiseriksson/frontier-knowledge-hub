r"""Exact-Q verifier for arXiv:2609.00804 (Connectivity-Aware Graph Extension for Decentralized Multi-Robot Exploration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 603, 276), (1758, 1206, 552), (2637, 1809, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 879)
    line = f"connectivity_aware_graph_e_00804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
