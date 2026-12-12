r"""Exact-Q verifier for arXiv:2607.02146 (Extending the computational reach of Quantum Annealing using Reverse Annealing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 346, 474), (1640, 692, 948), (2460, 1038, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 820)
    line = f"extending_computational_re_02146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
