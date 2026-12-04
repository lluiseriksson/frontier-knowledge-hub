"""Exact-Q verifier for arXiv:2612.04338 (SpatialDarwin elitist evolutionary harness selection)."""
import hashlib

def main():
    cands = [62, 58, 67, 65, 73, 71, 79]
    best = [cands[0]]
    for x in cands[1:]:
        best.append(x if x >= best[-1] else best[-1])
    assert best == [62, 62, 67, 67, 73, 73, 79]
    for a, b in zip(best, best[1:]):
        assert a <= b
    line = f"cands={cands} elitist_best={best}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
