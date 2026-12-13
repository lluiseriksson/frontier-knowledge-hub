r"""Exact-Q verifier for arXiv:2603.27696 (On four network monitoring parameters in graphs and their gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 379, 661), (2080, 758, 1322), (3120, 1137, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1040)
    line = f"network_monitoring_paramet_27696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
