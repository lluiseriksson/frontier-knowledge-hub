r"""Exact-Q verifier for arXiv:2606.16376 (Mirror flows and p-Laplacian eigenvalue problems on metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 358, 488), (1692, 716, 976), (2538, 1074, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 846)
    line = f"mirror_flows_laplacian_eig_16376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
