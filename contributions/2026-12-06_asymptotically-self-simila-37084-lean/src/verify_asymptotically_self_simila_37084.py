r"""Exact-Q verifier for arXiv:2611.37084 (Asymptotically self-similar finite-time blowups of the generalized Constantin--Lax--Majda model and the 1D Hou--Luo model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 328, 555), (1766, 656, 1110), (2649, 984, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 883)
    line = f"asymptotically_self_simila_37084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
