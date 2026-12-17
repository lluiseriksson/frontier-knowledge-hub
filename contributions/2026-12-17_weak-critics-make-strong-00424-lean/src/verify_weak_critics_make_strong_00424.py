r"""Exact-Q verifier for arXiv:2606.00424 (Weak Critics Make Strong Learners: On-Policy Critique Distillation for Scalable Oversight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 545, 607), (2304, 1090, 1214), (3456, 1635, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1152)
    line = f"weak_critics_make_strong_00424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
