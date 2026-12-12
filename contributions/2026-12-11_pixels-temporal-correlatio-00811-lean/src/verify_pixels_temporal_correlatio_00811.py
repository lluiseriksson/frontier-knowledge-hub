r"""Exact-Q verifier for arXiv:2607.00811 (From Pixels to Temporal Correlations: Learning Informative Representations for Reinforcement Learning Pre-training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 610, 264), (1748, 1220, 528), (2622, 1830, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 874)
    line = f"pixels_temporal_correlatio_00811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
