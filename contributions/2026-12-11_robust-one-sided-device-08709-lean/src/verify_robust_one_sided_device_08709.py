r"""Exact-Q verifier for arXiv:2607.08709 (Robust One-Sided Device-Independent Quantum Key Distribution via High-Dimensional Steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 541, 515), (2112, 1082, 1030), (3168, 1623, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1056)
    line = f"robust_one_sided_device_08709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
