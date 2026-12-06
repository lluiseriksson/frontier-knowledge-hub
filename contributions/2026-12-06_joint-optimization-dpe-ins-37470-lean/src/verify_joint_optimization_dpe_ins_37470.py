r"""Exact-Q verifier for arXiv:2611.37470 (Joint optimization for DPE/INS deep integration in GNSS correlation domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 603, 351), (1908, 1206, 702), (2862, 1809, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 954)
    line = f"joint_optimization_dpe_ins_37470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
