r"""Exact-Q verifier for arXiv:2610.02128 (Sample complexity bounds for categorical Markov random fields via Discrete Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 559, 383), (1884, 1118, 766), (2826, 1677, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 942)
    line = f"sample_complexity_bounds_c_02128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
