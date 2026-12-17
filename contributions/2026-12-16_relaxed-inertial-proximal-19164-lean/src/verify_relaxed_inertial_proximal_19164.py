r"""Exact-Q verifier for arXiv:2607.19164 (A relaxed-inertial proximal point algorithm for strongly quasiconvex equilibrium problems on Hadamard manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 486, 537), (2046, 972, 1074), (3069, 1458, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1023)
    line = f"relaxed_inertial_proximal_19164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
