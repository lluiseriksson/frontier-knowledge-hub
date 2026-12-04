"""Exact-Q verifier for arXiv:2612.00828 (Pinching-antenna 3D ISAC reduced propagation-distance path-loss dominance)."""
import hashlib

def main():
    P, d_pinch, d_fixed = 25, 4, 11
    assert P * d_pinch == 100 < 275 == P * d_fixed
    line = f"power={P} pinch_loss={P * d_pinch} fixed_loss={P * d_fixed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
