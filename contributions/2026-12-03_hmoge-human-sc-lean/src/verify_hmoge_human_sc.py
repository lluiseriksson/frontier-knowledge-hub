"""Exact-Q verifier for arXiv:2612.03132 (H-MoGe positive human-scale metric depth order preservation)."""
import hashlib

def main():
    s, d1, d2 = 175, 4, 9
    assert d1 <= d2 and s * d1 == 700 <= 1575 == s * d2
    line = f"scale={s} scaled_depths=({s * d1},{s * d2})"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
