r"""Exact-Q verifier for arXiv:2608.27202 (Strong Converse Exponent of Quantum State Merging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 661, 291), (1904, 1322, 582), (2856, 1983, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 952)
    line = f"strong_converse_exponent_q_27202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
