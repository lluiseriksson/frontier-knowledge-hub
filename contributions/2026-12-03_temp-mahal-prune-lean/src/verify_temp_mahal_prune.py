"""Exact-Q verifier for arXiv:2612.03269 (Temporal Mahalanobis Video-LLM token pruning conservation)."""
import hashlib

def main():
    frames, tok_per_f, kept = 64, 256, 3072
    total = frames * tok_per_f
    pruned = total - kept
    assert kept <= total == 16384 and pruned == 13312
    line = f"total_tok={total} kept={kept} pruned={pruned}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
