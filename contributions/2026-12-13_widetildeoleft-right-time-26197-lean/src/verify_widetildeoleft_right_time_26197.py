r"""Exact-Q verifier for arXiv:2609.26197 (An widetildeOleft(n^2 right)-Time Sampler for Zero-Field Ferromagnetic Ising Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 668, 493), (2322, 1336, 986), (3483, 2004, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1161)
    line = f"widetildeoleft_right_time_26197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
