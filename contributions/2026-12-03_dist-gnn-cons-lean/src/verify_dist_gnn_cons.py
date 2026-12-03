"""Exact-Q audit for arXiv:2612.03207 (Jingyao Zhang, Hyo-Sung Ahn, Seung-Beom Won):
Consensus-Based Distributed Learning of Graph Neural Networks:
exact rational verification of pairwise gossip/consensus averaging invariance:
replacing two node estimates (x1, x2) by their consensus update x1' = (1-a)*x1 + a*x2, x2' = a*x1 + (1-a)*x2
preserves the EXACT network sum (x1' + x2' == x1 + x2) and strictly narrows gap |x1' - x2'| for 0 < a < 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for a in (Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)):
        x1, x2 = Fraction(10), Fraction(40)
        y1 = (1 - a) * x1 + a * x2
        y2 = a * x1 + (1 - a) * x2
        assert y1 + y2 == x1 + x2
        assert abs(y1 - y2) < abs(x1 - x2)
    checks.append("dist_gnn_cons:gossip_sum_invariance=3/3")
    payload = "|".join(checks)
    print("DIST_GNN_CONS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
