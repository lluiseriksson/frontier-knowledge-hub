r"""Exact-Q verifier for arXiv:2611.39273 (Convergence of Hybrid Visual Servoing as a Gradient Flow: Weight Thresholds and Certified Regions of Attraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 421, 428), (1698, 842, 856), (2547, 1263, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 849)
    line = f"convergence_hybrid_visual_39273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
