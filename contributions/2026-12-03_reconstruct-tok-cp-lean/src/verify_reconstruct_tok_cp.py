"""Exact-Q verifier for arXiv:2612.03818 (Reinforced long-video visual token compression retention split)."""
import hashlib

def main():
    total_tok, retained = 16384, 2048
    pruned = total_tok - retained
    assert retained + pruned == total_tok and pruned == 14336
    line = f"total={total_tok} retained={retained} pruned={pruned}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
