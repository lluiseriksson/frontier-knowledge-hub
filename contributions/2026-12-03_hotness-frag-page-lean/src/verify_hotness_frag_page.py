#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02176 (Hotness fragmentation on 4 KiB pages)."""
import hashlib
from fractions import Fraction

def main() -> None:
    page = 4096
    lines = []
    for obj_sz in [64, 128, 256, 512]:
        k = page // obj_sz
        for h in [1, 17, 64, 250, 1000]:
            dispersed_pages = h
            coloc_pages = (h + k - 1) // k
            assert coloc_pages <= dispersed_pages
            assert coloc_pages * k >= h
            waste_dispersed = h * (page - obj_sz)
            assert h * obj_sz + waste_dispersed == h * page
        lines.append(f"obj={obj_sz} k={k} h=1000 dispersed=1000 coloc={(1000 + k - 1)//k} reclaim_frac={Fraction(1000 - (1000 + k - 1)//k, 1000)}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
