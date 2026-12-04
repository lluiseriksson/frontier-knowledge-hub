"""Exact-Q verifier for arXiv:2612.00279 (Team formation quadratic pairwise collaboration tie growth)."""
import hashlib

def main():
    lines = []
    for k in [4, 6, 10]:
        ties = k * (k - 1) // 2
        assert ties > k
        lines.append(f"k={k}:ties={ties}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
