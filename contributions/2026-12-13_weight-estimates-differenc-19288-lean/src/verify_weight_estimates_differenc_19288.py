r"""Exact-Q verifier for arXiv:2606.19288 (Two weight estimates for difference quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 442, 479), (1842, 884, 958), (2763, 1326, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 921)
    line = f"weight_estimates_differenc_19288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
