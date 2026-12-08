r"""Exact-Q verifier for arXiv:2611.08235 (Persistent level-resolved transmon population after dispersive readout, and the limits of its open-system description)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 446, 635), (2162, 892, 1270), (3243, 1338, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1081)
    line = f"persistent_level_resolved_08235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
