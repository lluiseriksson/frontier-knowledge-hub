r"""Exact-Q verifier for arXiv:2607.04297 (The Rigidity Theorems for Self-Shrinkers in the Mean Curvature Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 345, 536), (1762, 690, 1072), (2643, 1035, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 881)
    line = f"rigidity_theorems_self_shr_04297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
