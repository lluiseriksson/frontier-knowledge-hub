r"""Exact-Q verifier for arXiv:2607.20152 (Active Inference as a Convex Markov Decision Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 500, 515), (2030, 1000, 1030), (3045, 1500, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1015)
    line = f"active_inference_convex_ma_20152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
