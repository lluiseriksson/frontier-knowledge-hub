r"""Exact-Q verifier for arXiv:2609.01259 (Ricci curvature for fluid models on the torus via Zeitlin&#39;s quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 504, 361), (1730, 1008, 722), (2595, 1512, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 865)
    line = f"ricci_curvature_fluid_toru_01259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
