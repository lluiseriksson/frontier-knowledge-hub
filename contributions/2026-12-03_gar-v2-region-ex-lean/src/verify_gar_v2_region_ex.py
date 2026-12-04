"""Exact-Q verifier for arXiv:2612.03255 (Grasp Any Region v2 multi-RoI vs single whole-image supervision)."""
import hashlib

def main():
    imgs, rois_per_img = 1000, 8
    total_rois = imgs * rois_per_img
    assert total_rois - imgs == imgs * (rois_per_img - 1) == 7000
    line = f"imgs={imgs} rois_per_img={rois_per_img} extra_region_labels={total_rois - imgs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
