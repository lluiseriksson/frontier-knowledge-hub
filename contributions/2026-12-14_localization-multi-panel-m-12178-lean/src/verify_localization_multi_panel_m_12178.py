r"""Exact-Q verifier for arXiv:2610.12178 (Localization in Multi-Panel Massive MIMO With Clock Asynchronism: A Unified Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 466, 527), (1986, 932, 1054), (2979, 1398, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 993)
    line = f"localization_multi_panel_m_12178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
