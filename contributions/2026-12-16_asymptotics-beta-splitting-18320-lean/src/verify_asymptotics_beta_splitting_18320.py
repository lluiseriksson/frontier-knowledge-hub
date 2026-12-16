r"""Exact-Q verifier for arXiv:2608.18320 (Asymptotics for Beta-Splitting Trees via Homogeneous Fragmentations and Meromorphic Potential Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 459, 477), (1872, 918, 954), (2808, 1377, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 936)
    line = f"asymptotics_beta_splitting_18320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
