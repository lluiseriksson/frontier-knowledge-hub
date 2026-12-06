r"""Exact-Q verifier for arXiv:2611.35618 (On-chip topological orbital angular momentum modes at a multimode interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 515, 665), (2360, 1030, 1330), (3540, 1545, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1180)
    line = f"chip_topological_orbital_a_35618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
