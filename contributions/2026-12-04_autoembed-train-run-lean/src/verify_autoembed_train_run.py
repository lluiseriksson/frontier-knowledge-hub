"""Exact-Q verifier for arXiv:2612.01133 (AUTOEMBED coding-agent iterative embedding training best-so-far monotonicity)."""
import hashlib

def main():
    scores = [58, 63, 61, 69]
    best = []
    cur = 0
    for s in scores:
        cur = max(cur, s)
        best.append(cur)
    assert best == [58, 63, 63, 69] and best[0] <= best[-1]
    line = f"runs={len(scores)} best_init={best[0]} best_final={best[-1]}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
