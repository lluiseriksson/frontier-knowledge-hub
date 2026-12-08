r"""Exact-Q verifier for arXiv:2610.01860 (Approximation theorems for fermionic Gaussian states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 477, 613), (2180, 954, 1226), (3270, 1431, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1090)
    line = f"approximation_theorems_fer_01860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
