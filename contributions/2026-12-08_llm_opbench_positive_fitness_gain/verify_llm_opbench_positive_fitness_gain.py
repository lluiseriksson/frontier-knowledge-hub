"""Zero-float exact-Q verifier for arXiv:2612.11438 (LLM-OpBench Fitness & Rank Weights)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Fitness gain Delta f = max(f_child, 0) - max(max_p f_p, 0) and nonnegative quality q(b, i) >= 0
    parents = [Fraction(-1, 2), Fraction(3, 4), Fraction(5, 4)]
    p_best = max(max(parents), Fraction(0))
    children = [Fraction(-1, 4), Fraction(1, 1), Fraction(7, 4), Fraction(9, 4)]
    deltas = [max(fc, Fraction(0)) - p_best for fc in children]
    pos_gains = [max(d, Fraction(0)) for d in deltas]
    q_bi = sum(pos_gains) / len(pos_gains)
    assert q_bi >= Fraction(0)
    records.append({"p_best": str(p_best), "deltas": [str(d) for d in deltas], "q_bi": str(q_bi)})

    # 2. Geometric inverse-rank weights w_i = lam^(-(r - 1)) normalizing cleanly in Q
    for lam in (Fraction(3, 2), Fraction(2, 1), Fraction(3, 1)):
        ranks = [1, 2, 3, 4]
        ws = [Fraction(1) / (lam ** (r - 1)) for r in ranks]
        Z = sum(ws)
        probs = [w / Z for w in ws]
        assert sum(probs) == Fraction(1)
        assert all(probs[i] > probs[i + 1] > Fraction(0) for i in range(len(probs) - 1))
        records.append({"lam": str(lam), "p_top1": str(probs[0]), "p_last": str(probs[-1])})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
