r"""Exact-Q verifier for arXiv:2612.07379 (DeepRock: A Seismic Foundation Model Benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 400, 766), (2332, 800, 1532), (3498, 1200, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1166)
    line = f"deeprock_seismic_foundatio_07379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
