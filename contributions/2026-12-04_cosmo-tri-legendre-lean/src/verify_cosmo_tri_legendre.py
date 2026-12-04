"""Exact-Q verifier for arXiv:2612.00699 (Massive cosmological triangle momentum-conservation triangle inequality & semiperimeter)."""
import hashlib

def main():
    k1, k2, k3 = 7, 10, 13
    perim = k1 + k2 + k3
    assert k3 < k1 + k2 and perim == 30 and 2 * k3 < perim
    line = f"k1={k1} k2={k2} k3={k3} perim={perim} excess={k1 + k2 - k3}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
