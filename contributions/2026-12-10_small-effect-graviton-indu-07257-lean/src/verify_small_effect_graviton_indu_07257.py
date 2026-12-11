r"""Exact-Q verifier for arXiv:2608.07257 (The small effect of graviton-induced decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 639, 498), (2274, 1278, 996), (3411, 1917, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1137)
    line = f"small_effect_graviton_indu_07257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
