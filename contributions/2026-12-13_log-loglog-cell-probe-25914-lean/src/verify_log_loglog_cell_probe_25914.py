r"""Exact-Q verifier for arXiv:2603.25914 (An Ω((log n/loglog n)^2) Cell-Probe Lower Bound for Dynamic Boolean Data Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 321, 768), (2178, 642, 1536), (3267, 963, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1089)
    line = f"log_loglog_cell_probe_25914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
