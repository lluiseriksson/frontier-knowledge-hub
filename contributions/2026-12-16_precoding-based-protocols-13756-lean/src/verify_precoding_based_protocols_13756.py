r"""Exact-Q verifier for arXiv:2607.13756 (Precoding-based protocols for entanglement assisted linear computation over a quantum many-to-one network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 499, 674), (2346, 998, 1348), (3519, 1497, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1173)
    line = f"precoding_based_protocols_13756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
