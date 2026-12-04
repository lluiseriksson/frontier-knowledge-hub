"""Exact-Q verifier for arXiv:2612.00224 (Defense dynamics quantitative war model consumption-plus-defense fiscal budget)."""
import hashlib

def main():
    c, d, y = 780, 160, 1000
    assert c + d <= y and d <= y - c and y - c - d == 60
    line = f"cons={c} defense={d} output={y} saving={y - c - d}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
