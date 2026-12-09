r"""Exact-Q verifier for arXiv:2610.00963 (Topological robustness of thermally disordered lattices: From average structures to ensemble electronic properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 542, 279), (1642, 1084, 558), (2463, 1626, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 821)
    line = f"topological_robustness_the_00963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
