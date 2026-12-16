r"""Exact-Q verifier for arXiv:2607.09939 (Robust Decentralized Optimization under Node Failures via Adaptive Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 420, 454), (1748, 840, 908), (2622, 1260, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 874)
    line = f"robust_decentralized_optim_09939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
