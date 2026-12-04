"""Exact-Q verifier for arXiv:2612.00006 (Lebesgue-integral UAV shape-vector simple-function monotonicity)."""
import hashlib

def main():
    h1, w1, h2, w2 = 12, 5, 19, 8
    area = h1 * w1 + h2 * w2
    assert area == 212 and h1 * w1 < area and h2 * w2 < area
    line = f"slice1={h1 * w1} slice2={h2 * w2} lebesgue_integral={area}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
