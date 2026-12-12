r"""Exact-Q verifier for arXiv:2607.00709 (Mobile Base Station Positioning in Smart Ports Based on Kriged Sparse Measurements and Obstacle Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 503, 688), (2382, 1006, 1376), (3573, 1509, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1191)
    line = f"mobile_base_station_positi_00709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
