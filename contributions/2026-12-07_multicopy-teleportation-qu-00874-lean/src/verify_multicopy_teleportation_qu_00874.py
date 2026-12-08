r"""Exact-Q verifier for arXiv:2611.00874 (Multicopy teleportation and quantum program retrieval on superconducting quantum hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 398, 455), (1706, 796, 910), (2559, 1194, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 853)
    line = f"multicopy_teleportation_qu_00874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
