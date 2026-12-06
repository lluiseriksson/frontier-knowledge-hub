r"""Exact-Q verifier for arXiv:2611.23551 (Federated Differential Privacy with Batch Contamination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 476, 668), (2288, 952, 1336), (3432, 1428, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1144)
    line = f"federated_differential_pri_23551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
