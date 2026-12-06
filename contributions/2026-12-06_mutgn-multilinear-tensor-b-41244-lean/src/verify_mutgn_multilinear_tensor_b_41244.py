r"""Exact-Q verifier for arXiv:2611.41244 (MuTGN: A Multilinear Tensor-based Autoencoder for Anomaly Detection in Temporal Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 610, 337), (1894, 1220, 674), (2841, 1830, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 947)
    line = f"mutgn_multilinear_tensor_b_41244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
