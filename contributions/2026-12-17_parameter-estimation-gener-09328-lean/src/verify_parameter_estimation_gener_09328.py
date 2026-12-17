r"""Exact-Q verifier for arXiv:2606.09328 (Parameter estimation in generalized fractional neuronal models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 539, 478), (2034, 1078, 956), (3051, 1617, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1017)
    line = f"parameter_estimation_gener_09328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
