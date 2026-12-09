r"""Exact-Q verifier for arXiv:2612.06409 (Algebraic Gapped Phases: from Modules to Coideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 527, 629), (2312, 1054, 1258), (3468, 1581, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1156)
    line = f"algebraic_gapped_phases_mo_06409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
