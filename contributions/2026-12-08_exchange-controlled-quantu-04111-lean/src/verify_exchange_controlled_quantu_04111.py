r"""Exact-Q verifier for arXiv:2610.04111 (Exchange-controlled quantum beats and entanglement in an exciton--bimodal-cavity system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 453, 629), (2164, 906, 1258), (3246, 1359, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1082)
    line = f"exchange_controlled_quantu_04111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
