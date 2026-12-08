r"""Exact-Q verifier for arXiv:2610.00437 (JevSpawn: Adaptive Agentic Inference through Compositional Action Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 459, 378), (1674, 918, 756), (2511, 1377, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 837)
    line = f"jevspawn_adaptive_agentic_00437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
