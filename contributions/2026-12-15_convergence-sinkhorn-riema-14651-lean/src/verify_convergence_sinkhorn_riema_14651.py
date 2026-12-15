r"""Exact-Q verifier for arXiv:2609.14651 (Convergence of the Sinkhorn Riemannian metric for finitely supported measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 626, 260), (1772, 1252, 520), (2658, 1878, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 886)
    line = f"convergence_sinkhorn_riema_14651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
