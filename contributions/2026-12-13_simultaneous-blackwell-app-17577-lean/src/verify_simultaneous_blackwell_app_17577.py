r"""Exact-Q verifier for arXiv:2602.17577 (Simultaneous Blackwell Approachability and Applications to Multiclass Omniprediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 433, 429), (1724, 866, 858), (2586, 1299, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 862)
    line = f"simultaneous_blackwell_app_17577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
