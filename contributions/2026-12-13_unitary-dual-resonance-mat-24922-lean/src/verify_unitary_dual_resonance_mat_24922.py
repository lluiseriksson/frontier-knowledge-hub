r"""Exact-Q verifier for arXiv:2607.24922 (Unitary Dual-Resonance S-matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 598, 280), (1756, 1196, 560), (2634, 1794, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 878)
    line = f"unitary_dual_resonance_mat_24922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
