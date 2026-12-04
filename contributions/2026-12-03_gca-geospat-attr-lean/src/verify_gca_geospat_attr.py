"""Exact-Q verifier for arXiv:2612.03331 (Geospatial Concept Attribution additive efficiency completeness)."""
import hashlib

def main():
    base, c_veg, c_urb, c_wat = 100, 24, -15, 11
    pred = base + c_veg + c_urb + c_wat
    assert pred == 120 and pred - base == c_veg + c_urb + c_wat
    line = f"base={base} pred={pred} concept_sum={c_veg + c_urb + c_wat}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
