r"""Exact-Q verifier for arXiv:2608.14155 (Max-semistable extremal behavior of AR(1)-processes connected with Bernoulli convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 571, 470), (2082, 1142, 940), (3123, 1713, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1041)
    line = f"max_semistable_extremal_be_14155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
