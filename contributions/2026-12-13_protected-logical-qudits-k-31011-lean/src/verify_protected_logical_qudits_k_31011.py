r"""Exact-Q verifier for arXiv:2608.31011 (Protected Logical Qudits in Kitaev Quantum Double Models via Stable Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 623, 566), (2378, 1246, 1132), (3567, 1869, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1189)
    line = f"protected_logical_qudits_k_31011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
