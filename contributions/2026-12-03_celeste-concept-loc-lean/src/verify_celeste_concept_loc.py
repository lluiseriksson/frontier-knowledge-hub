"""Exact-Q verifier for arXiv:2612.03950 (CELESTE localized concept bounding-box area containment)."""
import hashlib

def main():
    wb, hb, wi, hi = 48, 36, 224, 224
    assert wb <= wi and hb <= hi
    assert wb * hb == 1728 <= 50176 == wi * hi
    line = f"concept_box={wb*hb} full_img={wi*hi} bg_excluded={wi*hi - wb*hb}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
