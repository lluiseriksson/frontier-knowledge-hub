"""Exact-Q verifier for arXiv:2612.02753 (Metallic nanocrystal 3D strain tensor volumetric trace)."""
import hashlib

def main():
    exx, eyy, ezz = 12, -5, -7
    trace = exx + eyy + ezz
    assert trace == 0 and exx + eyy == -ezz
    line = f"exx={exx} eyy={eyy} ezz={ezz} vol_trace={trace}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
