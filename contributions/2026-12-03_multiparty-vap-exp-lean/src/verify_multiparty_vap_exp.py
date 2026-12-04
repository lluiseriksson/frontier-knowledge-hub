"""Exact-Q verifier for arXiv:2612.03513 (Multiparty VAP linear vs exponential state space)."""
import hashlib

def main():
    lines = []
    for m in [3, 4, 6, 10]:
        assert 2 * m < 2 ** m
        lines.append(f"M={m}:lin={2*m} exp={2**m}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
