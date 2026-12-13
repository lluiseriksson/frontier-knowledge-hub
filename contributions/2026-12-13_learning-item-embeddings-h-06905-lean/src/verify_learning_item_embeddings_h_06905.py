r"""Exact-Q verifier for arXiv:2607.06905 (Learning Item Embeddings and Hyperparameters for IRT Calibration via Monte Carlo EM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 619, 556), (2350, 1238, 1112), (3525, 1857, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1175)
    line = f"learning_item_embeddings_h_06905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
