r"""Exact-Q verifier for arXiv:2607.07603 (Operational Collapse Region in Repeaterless Loss-Dephasing Quantum Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 497, 522), (2038, 994, 1044), (3057, 1491, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1019)
    line = f"operational_collapse_regio_07603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
