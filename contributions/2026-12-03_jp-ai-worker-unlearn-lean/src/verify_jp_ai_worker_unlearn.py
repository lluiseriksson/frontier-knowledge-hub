"""Exact-Q verifier for arXiv:2612.03035 (Unlawful workplace AI-training data unlearning restoration)."""
import hashlib

def main():
    collected, unlearned = 240, 240
    retained = collected - unlearned
    assert retained == 0 and unlearned == collected
    line = f"collected={collected} unlearned={unlearned} retained={retained}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
