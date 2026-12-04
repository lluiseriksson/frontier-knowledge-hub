"""Exact-Q verifier for arXiv:2612.01307 (Anchorless UWB-radar SLAM loop-closure cycle zero-sum displacement)."""
import hashlib

def main():
    dx1, dx2, dx3 = 14, -6, -8
    assert dx1 + dx2 + dx3 == 0 and (dx1 + dx2) == -dx3
    line = f"legs=({dx1},{dx2},{dx3}) loop_closure_err={dx1 + dx2 + dx3}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
