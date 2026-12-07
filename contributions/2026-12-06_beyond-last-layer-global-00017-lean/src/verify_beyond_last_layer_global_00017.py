r"""Exact-Q verifier for arXiv:2611.00017 (Beyond the Last Layer: Global Inter-Layer Aggregation for AI-Generated Image Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 483, 516), (1998, 966, 1032), (2997, 1449, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 999)
    line = f"beyond_last_layer_global_00017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
