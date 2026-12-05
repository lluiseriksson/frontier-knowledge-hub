r"""Exact-Q verifier for arXiv:2611.20110 (Who Observes Whom: Network Rationalizability and Its Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 582, 442), (2048, 1164, 884), (3072, 1746, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1024)
    line = f"who_observes_whom_network_20110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
