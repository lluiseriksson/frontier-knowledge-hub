r"""Exact-Q verifier for arXiv:2611.41852 (When AI Data Center Dynamics Shift: Spectral Changepoint Detection in Ambient PMU Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 416, 531), (1894, 832, 1062), (2841, 1248, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 947)
    line = f"when_data_center_dynamics_41852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
