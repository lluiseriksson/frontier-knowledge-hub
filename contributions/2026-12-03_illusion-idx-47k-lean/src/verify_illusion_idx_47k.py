"""Exact-Q audit for arXiv:2612.02924 (Eiji Watanabe):
Illusion-image-index: an index of 47,000 visual-illusion images from the web, with model labels checked by a blind human rater:
exact integer verification of 2-stage dataset deduplication hierarchy:
60,362 raw source records -> 55,468 files (-4,894 duplicate sources) -> 47,413 distinct pictures
(-8,055 duplicate files), telescoping to exact 12,949 total deduplicated entries!"""
import hashlib

def main():
    checks = []
    npic, nfil, nsrc = 47413, 55468, 60362
    assert npic < nfil < nsrc
    assert (nsrc - nfil) + (nfil - npic) == nsrc - npic == 12949
    checks.append("illusion_idx_47k:dedup_telescope_12949=2/2")
    payload = "|".join(checks)
    print("ILLUSION_IDX_47K:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
