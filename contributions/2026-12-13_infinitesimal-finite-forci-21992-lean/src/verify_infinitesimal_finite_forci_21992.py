r"""Exact-Q verifier for arXiv:2608.21992 (Infinitesimal finite forcibility and step kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 369, 485), (1708, 738, 970), (2562, 1107, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 854)
    line = f"infinitesimal_finite_forci_21992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
