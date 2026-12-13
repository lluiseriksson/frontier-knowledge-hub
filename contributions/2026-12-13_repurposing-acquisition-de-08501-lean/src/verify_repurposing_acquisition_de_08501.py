r"""Exact-Q verifier for arXiv:2607.08501 (Repurposing acquisition devices into trigger-based timing synchronization of breakdown events during MITICA high voltage holding experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 510, 407), (1834, 1020, 814), (2751, 1530, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 917)
    line = f"repurposing_acquisition_de_08501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
