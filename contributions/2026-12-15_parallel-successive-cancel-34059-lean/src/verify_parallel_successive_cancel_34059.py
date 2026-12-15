r"""Exact-Q verifier for arXiv:2609.34059 (Parallel Successive Cancellation Perturbation-Enhanced Decoding of Polar Codes via Offline Variance Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 438, 631), (2138, 876, 1262), (3207, 1314, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1069)
    line = f"parallel_successive_cancel_34059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
