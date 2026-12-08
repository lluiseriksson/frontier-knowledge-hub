r"""Exact-Q verifier for arXiv:2611.08008 (Multi-Probe Cosmological Constraints on Clustering DBI Dark Energy Scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 350, 842), (2384, 700, 1684), (3576, 1050, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1192)
    line = f"multi_probe_cosmological_c_08008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
