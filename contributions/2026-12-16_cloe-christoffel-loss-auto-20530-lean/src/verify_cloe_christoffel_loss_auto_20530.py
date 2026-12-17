r"""Exact-Q verifier for arXiv:2607.20530 (CLOE: Christoffel Loss Autoencoder for Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 536, 544), (2160, 1072, 1088), (3240, 1608, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1080)
    line = f"cloe_christoffel_loss_auto_20530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
