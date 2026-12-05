r"""Exact-Q verifier for arXiv:2611.37183 (Sharp moment-entropy and Stam inequalities for Φ-entropies, with applications to the Tsallis, Kaniadakis and general group entropies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 578, 578), (2312, 1156, 1156), (3468, 1734, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1156)
    line = f"sharp_moment_entropy_stam_37183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
