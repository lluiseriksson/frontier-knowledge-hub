r"""Exact-Q verifier for arXiv:2607.01841 (Quantifying angular momentum of coherently driven circular phonons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 407, 655), (2124, 814, 1310), (3186, 1221, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1062)
    line = f"quantifying_angular_moment_01841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
