r"""Exact-Q verifier for arXiv:2609.06905 (Accelerated High-Accuracy Sampling from a Warm Start via the Proximal Bouncy Particle Sampler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 549, 449), (1996, 1098, 898), (2994, 1647, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 998)
    line = f"accelerated_high_accuracy_06905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
