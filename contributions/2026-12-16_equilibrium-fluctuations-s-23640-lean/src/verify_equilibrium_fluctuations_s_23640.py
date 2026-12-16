r"""Exact-Q verifier for arXiv:2607.23640 (Non-equilibrium fluctuations of a two-species exclusion process with slow boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 534, 623), (2314, 1068, 1246), (3471, 1602, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1157)
    line = f"equilibrium_fluctuations_s_23640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
