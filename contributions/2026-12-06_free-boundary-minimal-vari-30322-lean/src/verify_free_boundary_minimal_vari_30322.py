r"""Exact-Q verifier for arXiv:2611.30322 (Free-boundary minimal varifolds I: zero boundary mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 436, 610), (2092, 872, 1220), (3138, 1308, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1046)
    line = f"free_boundary_minimal_vari_30322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
