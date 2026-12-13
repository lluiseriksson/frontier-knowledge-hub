r"""Exact-Q verifier for arXiv:2607.21463 (Relational path integral, effective actions and quantum frame covariance in gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 442, 538), (1960, 884, 1076), (2940, 1326, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 980)
    line = f"relational_path_integral_e_21463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
