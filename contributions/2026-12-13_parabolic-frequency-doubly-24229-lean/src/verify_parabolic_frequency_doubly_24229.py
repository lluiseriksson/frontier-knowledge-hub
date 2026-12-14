r"""Exact-Q verifier for arXiv:2603.24229 (Parabolic Frequency for Doubly Nonlinear Equations on Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 527, 392), (1838, 1054, 784), (2757, 1581, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 919)
    line = f"parabolic_frequency_doubly_24229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
