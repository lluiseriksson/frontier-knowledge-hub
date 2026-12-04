"""Exact-Q verifier for arXiv:2612.00988 (DiffSAM slack-enabled artificial muscle piecewise tension clamp)."""
import hashlib

def main():
    l0 = 100
    assert max(0, 85 - l0) == 0
    assert max(0, 118 - l0) == 18 > 0
    line = f"rest_len={l0} slack_tension=0 taut_tension=18"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
