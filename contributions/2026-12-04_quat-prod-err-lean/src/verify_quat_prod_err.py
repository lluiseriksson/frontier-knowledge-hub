"""Exact-Q verifier for arXiv:2612.04813 (Ordered quaternion product norm-multiplicativity exact integer identity)."""
import hashlib
from fractions import Fraction

def qmul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2,
    )

def nsq(q):
    return sum(c * c for c in q)

def main():
    pairs = [((1, 2, 3, 4), (2, -1, 5, 1)), ((3, -2, 1, 0), (1, 1, -2, 4)), ((0, 1, 2, -3), (4, -1, 0, 2))]
    for p, q in pairs:
        pq = qmul(p, q)
        assert nsq(pq) == nsq(p) * nsq(q)
    r = Fraction(nsq(qmul(pairs[0][0], pairs[0][1])), nsq(pairs[0][0]))
    line = f"quat_prod_err cases={len(pairs)} norm_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
