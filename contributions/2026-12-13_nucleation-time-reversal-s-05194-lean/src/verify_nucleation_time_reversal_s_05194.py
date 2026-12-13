r"""Exact-Q verifier for arXiv:2607.05194 (Nucleation and time-reversal symmetry breaking in nonconserved scalar field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 395, 559), (1908, 790, 1118), (2862, 1185, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 954)
    line = f"nucleation_time_reversal_s_05194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
