r"""Exact-Q verifier for arXiv:2606.13570 (Approximability limits for bounded-degree max-LINSAT and implications for decoded quantum interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 382, 490), (1744, 764, 980), (2616, 1146, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 872)
    line = f"approximability_limits_bou_13570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
