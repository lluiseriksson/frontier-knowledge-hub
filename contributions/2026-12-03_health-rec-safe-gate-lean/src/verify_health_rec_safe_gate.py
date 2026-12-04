"""Exact-Q verifier for arXiv:2612.01939 (Constraint-gated health recommender)."""
import hashlib

def main():
    # (item, utility, safe)
    cands = [("A", 95, False), ("B", 82, True), ("C", 88, True), ("D", 70, True)]
    safe_cands = [c for c in cands if c[2]]
    best_safe = max(safe_cands, key=lambda x: x[1])
    assert best_safe == ("C", 88, True)
    assert all(best_safe[1] >= x[1] for x in safe_cands)
    line = f"total={len(cands)} safe={len(safe_cands)} chosen={best_safe[0]} util={best_safe[1]}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
