"""Exact-Q verifier for arXiv:2612.03309 (Token-space arbitrary-time 3D geometry convex interpolation)."""
import hashlib

def main():
    S, x1, x2, a = 100, 20, 80, 35
    interp = a * x2 + (S - a) * x1
    assert S * x1 <= interp <= S * x2
    line = f"S={S} x1={x1} x2={x2} a={a} scaled_interp={interp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
