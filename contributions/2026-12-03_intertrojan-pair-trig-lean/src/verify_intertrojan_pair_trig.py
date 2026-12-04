"""Exact-Q verifier for arXiv:2612.03110 (InterTrojan multi-agent teammate interaction pair growth)."""
import hashlib

def main():
    n = 6
    pairs_n = n * (n - 1) // 2
    pairs_next = (n + 1) * n // 2
    assert pairs_n == 15 and pairs_next == 21 and pairs_next - pairs_n == n
    line = f"agents={n} pairs={pairs_n} next_pairs={pairs_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
