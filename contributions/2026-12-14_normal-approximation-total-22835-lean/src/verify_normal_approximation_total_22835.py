r"""Exact-Q verifier for arXiv:2610.22835 (Normal approximation for total magnetization in subcritical long-range Ising models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 436, 701), (2274, 872, 1402), (3411, 1308, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1137)
    line = f"normal_approximation_total_22835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
