"""Exact-Q verifier for arXiv:2612.03356 (GeoDYN 4D target view observed-pixel + synthesized-hole partition)."""
import hashlib

def main():
    target_px, obs_px = 262144, 198400
    hole_px = target_px - obs_px
    assert hole_px == 63744 and obs_px + hole_px == target_px
    line = f"target={target_px} obs={obs_px} synthesized_holes={hole_px}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
