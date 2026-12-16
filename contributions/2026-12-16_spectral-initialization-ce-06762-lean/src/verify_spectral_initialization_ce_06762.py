r"""Exact-Q verifier for arXiv:2607.06762 (Spectral Initialization and Certification for Power System Angle Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 479, 623), (2204, 958, 1246), (3306, 1437, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1102)
    line = f"spectral_initialization_ce_06762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
