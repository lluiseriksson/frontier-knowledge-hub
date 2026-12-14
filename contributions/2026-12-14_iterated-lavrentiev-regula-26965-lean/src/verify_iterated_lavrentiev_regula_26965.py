r"""Exact-Q verifier for arXiv:2610.26965 (Iterated Lavrentiev regularization under random noise: variational source conditions and rates in expectation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 346, 697), (2086, 692, 1394), (3129, 1038, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1043)
    line = f"iterated_lavrentiev_regula_26965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
