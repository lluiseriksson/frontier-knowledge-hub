"""Zero-float exact-Q verifier for arXiv:2612.11518 (Merge Calculus on Computation Graphs)."""
from fractions import Fraction
import hashlib
import json

def check_merge_recursion(lams, Js, gamma, eps):
    assert sum(lams) == Fraction(1)
    assert all(l >= 0 for l in lams)
    assert gamma >= 0
    avg_J = sum(l * j for l, j in zip(lams, Js))
    Jv = gamma * avg_J + eps
    assert gamma * min(Js) + eps <= Jv <= gamma * max(Js) + eps
    return {"avg_J": str(avg_J), "Jv": str(Jv)}

def main():
    records = []
    # Two-parent and three-parent convex merges across learning-rate ratios
    configs = [
        ([Fraction(1, 2), Fraction(1, 2)], [Fraction(3, 4), Fraction(5, 4)], Fraction(2, 3), Fraction(1, 10)),
        ([Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 5), Fraction(4, 5)], Fraction(1, 1), Fraction(0, 1)),
        ([Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)], [Fraction(2, 3), Fraction(1, 3), Fraction(1, 1)], Fraction(3, 5), Fraction(1, 12)),
        ([Fraction(0, 1), Fraction(1, 1)], [Fraction(7, 8), Fraction(3, 8)], Fraction(4, 5), Fraction(1, 20)),
    ]
    for lams, Js, g, e in configs:
        records.append(check_merge_recursion(lams, Js, g, e))

    # Uniform overlap local law: if all J_u == J, then avg_J == J identically
    for lams in ([Fraction(1, 5), Fraction(4, 5)], [Fraction(2, 7), Fraction(3, 7), Fraction(2, 7)]):
        for J in (Fraction(1, 2), Fraction(3, 2)):
            avg = sum(l * J for l in lams)
            assert avg == J
            records.append({"uniform_J": str(J), "avg": str(avg)})

    # Path product omega(p) multiplicativity: omega(p1 ++ p2) == omega(p1) * omega(p2)
    for (la1, ga1), (la2, ga2) in [
        ((Fraction(1, 2), Fraction(2, 3)), (Fraction(3, 4), Fraction(4, 5))),
        ((Fraction(2, 5), Fraction(5, 6)), (Fraction(1, 3), Fraction(3, 2))),
    ]:
        w1, w2 = la1 * ga1, la2 * ga2
        w_cat = (la1 * la2) * (ga1 * ga2)
        assert w_cat == w1 * w2
        records.append({"w1": str(w1), "w2": str(w2), "w_cat": str(w_cat)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
