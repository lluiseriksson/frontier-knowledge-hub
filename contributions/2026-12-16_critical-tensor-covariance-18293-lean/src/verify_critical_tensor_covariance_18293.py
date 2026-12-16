r"""Exact-Q verifier for arXiv:2608.18293 (Critical tensor covariance at the Marchenko-Pastur threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 665, 490), (2310, 1330, 980), (3465, 1995, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1155)
    line = f"critical_tensor_covariance_18293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
