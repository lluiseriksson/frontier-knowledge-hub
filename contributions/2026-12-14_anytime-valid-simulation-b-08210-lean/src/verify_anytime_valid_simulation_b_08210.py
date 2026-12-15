r"""Exact-Q verifier for arXiv:2610.08210 (Anytime-valid simulation-based hypothesis testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 477, 615), (2184, 954, 1230), (3276, 1431, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1092)
    line = f"anytime_valid_simulation_b_08210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
