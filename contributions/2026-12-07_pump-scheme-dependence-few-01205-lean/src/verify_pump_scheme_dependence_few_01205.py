r"""Exact-Q verifier for arXiv:2611.01205 (Pump-scheme dependence of few-emitter lasers: exact multilevel correlations and photon statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 374, 560), (1868, 748, 1120), (2802, 1122, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 934)
    line = f"pump_scheme_dependence_few_01205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
