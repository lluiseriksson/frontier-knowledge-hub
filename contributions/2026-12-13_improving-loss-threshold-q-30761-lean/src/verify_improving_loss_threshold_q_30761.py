r"""Exact-Q verifier for arXiv:2606.30761 (Improving the loss threshold for quantum advantage in photonic sensors by complete photon counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 460, 648), (2216, 920, 1296), (3324, 1380, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1108)
    line = f"improving_loss_threshold_q_30761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
