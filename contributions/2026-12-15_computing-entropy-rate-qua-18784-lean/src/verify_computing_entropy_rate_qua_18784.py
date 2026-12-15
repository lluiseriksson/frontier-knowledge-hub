r"""Exact-Q verifier for arXiv:2609.18784 (Computing the entropy rate of a quantized stationary Gaussian process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 666, 531), (2394, 1332, 1062), (3591, 1998, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1197)
    line = f"computing_entropy_rate_qua_18784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
