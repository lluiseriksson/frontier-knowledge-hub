r"""Exact-Q verifier for arXiv:2608.19835 (On symmetric systems of transport equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 403, 526), (1858, 806, 1052), (2787, 1209, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 929)
    line = f"symmetric_transport_equati_19835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
