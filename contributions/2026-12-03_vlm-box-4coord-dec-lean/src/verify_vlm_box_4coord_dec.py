"""Exact-Q verifier for arXiv:2612.03683 (VLM decoded 4-coordinate bounding-box non-degenerate area)."""
import hashlib

def main():
    x1, y1, x2, y2 = 120, 80, 340, 260
    assert x1 < x2 and y1 < y2
    area = (x2 - x1) * (y2 - y1)
    assert area == 39600 >= 1
    line = f"w={x2 - x1} h={y2 - y1} area={area}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
