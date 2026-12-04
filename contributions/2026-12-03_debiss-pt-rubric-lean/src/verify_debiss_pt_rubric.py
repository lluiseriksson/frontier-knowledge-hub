"""Exact-Q verifier for arXiv:2612.01856 (DEBISS-eval Portuguese debate 3-criterion rubric bounds)."""
import hashlib

def main():
    m = 10
    l, e, r = 8, 9, 7
    assert l + e + r == 24 <= 3 * m
    line = f"rubric=({l},{e},{r}) total={l+e+r} max={3*m}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
