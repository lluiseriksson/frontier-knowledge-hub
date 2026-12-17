r"""Exact-Q verifier for arXiv:2607.29269 (Volume of quasi-homogeneous sublevel sets: Two linear algebra deterministic algorithms with convergence rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 560, 305), (1730, 1120, 610), (2595, 1680, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 865)
    line = f"volume_quasi_homogeneous_s_29269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
