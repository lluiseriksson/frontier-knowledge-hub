"""Exact-Q verifier for arXiv:2612.02608 (Video Colorization 13-method benchmark pairwise comparison count)."""
import hashlib

def main():
    n = 13
    ordered_pairs = n * (n - 1)
    unordered_pairs = ordered_pairs // 2
    assert ordered_pairs == 156 and unordered_pairs == 78 and 2 * unordered_pairs == ordered_pairs
    line = f"methods={n} ordered_pairs={ordered_pairs} unordered_pairs={unordered_pairs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
