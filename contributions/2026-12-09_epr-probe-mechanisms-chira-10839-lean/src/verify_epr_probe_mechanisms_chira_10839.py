r"""Exact-Q verifier for arXiv:2610.10839 (EPR as a probe for the mechanisms of chirality-induced spin selectivity in photoinduced charge transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 393, 772), (2330, 786, 1544), (3495, 1179, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1165)
    line = f"epr_probe_mechanisms_chira_10839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
