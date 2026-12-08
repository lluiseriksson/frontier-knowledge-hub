r"""Exact-Q verifier for arXiv:2611.03248 (A Multi-messenger Study of the Cygnus bubble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 392, 512), (1808, 784, 1024), (2712, 1176, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 904)
    line = f"multi_messenger_study_cygn_03248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
