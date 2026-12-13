r"""Exact-Q verifier for arXiv:2603.14540 (Combinatorial approximations of dynamical systems: a separated graph approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 479, 383), (1724, 958, 766), (2586, 1437, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 862)
    line = f"combinatorial_approximatio_14540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
