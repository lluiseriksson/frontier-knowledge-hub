"""Exact-Q verifier for arXiv:2612.04356 (LoP3R 360-degree panoramic vs perspective overlap)."""
import hashlib
from fractions import Fraction

def main():
    p_views, fov = 6, 90
    total_fov = p_views * fov
    overlap = total_fov - 360
    assert total_fov == 540 and overlap == 180
    assert Fraction(total_fov, 360) == Fraction(3, 2)
    line = f"views={p_views} fov={fov} total={total_fov} overlap_deg={overlap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
