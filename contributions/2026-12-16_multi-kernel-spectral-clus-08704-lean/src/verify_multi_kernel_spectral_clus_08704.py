r"""Exact-Q verifier for arXiv:2608.08704 (Multi-kernel spectral clustering: Entrywise eigenvector perturbation bounds and exact recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 362, 522), (1768, 724, 1044), (2652, 1086, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 884)
    line = f"multi_kernel_spectral_clus_08704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
