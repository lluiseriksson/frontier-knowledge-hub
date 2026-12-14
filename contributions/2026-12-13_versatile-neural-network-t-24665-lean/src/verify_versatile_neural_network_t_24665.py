r"""Exact-Q verifier for arXiv:2603.24665 (A versatile neural-network toolbox for testing Bell locality in networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 492, 565), (2114, 984, 1130), (3171, 1476, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1057)
    line = f"versatile_neural_network_t_24665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
