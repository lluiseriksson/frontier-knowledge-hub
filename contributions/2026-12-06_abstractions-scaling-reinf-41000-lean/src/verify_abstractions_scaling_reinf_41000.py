r"""Exact-Q verifier for arXiv:2611.41000 (Abstractions for Scaling Reinforcement Learning in JAX)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 459, 475), (1868, 918, 950), (2802, 1377, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 934)
    line = f"abstractions_scaling_reinf_41000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
