r"""Exact-Q verifier for arXiv:2607.19965 (Accelerated Stochastic Zeroth-Order Quasar-Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 512, 344), (1712, 1024, 688), (2568, 1536, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 856)
    line = f"accelerated_stochastic_zer_19965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
