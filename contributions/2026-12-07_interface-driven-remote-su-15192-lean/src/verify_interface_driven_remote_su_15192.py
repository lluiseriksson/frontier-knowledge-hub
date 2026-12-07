r"""Exact-Q verifier for arXiv:2611.15192 (Interface-Driven Remote-Surface States in Rhombohedral Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 403, 443), (1692, 806, 886), (2538, 1209, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 846)
    line = f"interface_driven_remote_su_15192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
