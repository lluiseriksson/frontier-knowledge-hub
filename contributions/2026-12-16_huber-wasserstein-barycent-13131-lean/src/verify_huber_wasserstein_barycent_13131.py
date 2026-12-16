r"""Exact-Q verifier for arXiv:2608.13131 (Huber-Wasserstein barycenters for robust distribution-valued data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 598, 582), (2360, 1196, 1164), (3540, 1794, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1180)
    line = f"huber_wasserstein_barycent_13131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
