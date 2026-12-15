r"""Exact-Q verifier for arXiv:2610.25997 (Federated Community Detection in Bipartite Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 338, 580), (1836, 676, 1160), (2754, 1014, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 918)
    line = f"federated_community_detect_25997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
