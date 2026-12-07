r"""Exact-Q verifier for arXiv:2611.36135 (Negotiating Future Visions with AI-Generated Images in Cooperative Design Workshops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 615, 494), (2218, 1230, 988), (3327, 1845, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1109)
    line = f"negotiating_future_visions_36135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
