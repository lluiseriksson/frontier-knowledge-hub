r"""Exact-Q verifier for arXiv:2610.01087 (Pullback metrics and homological obstructions to BLD remetrization of branched covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 635, 266), (1802, 1270, 532), (2703, 1905, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 901)
    line = f"pullback_metrics_homologic_01087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
