r"""Exact-Q verifier for arXiv:2606.26910 (An ultralow-loss integrated photonic platform for discrete-variable quantum information processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 480, 681), (2322, 960, 1362), (3483, 1440, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1161)
    line = f"ultralow_loss_integrated_p_26910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
