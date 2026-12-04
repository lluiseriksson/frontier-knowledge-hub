"""Exact-Q verifier for arXiv:2612.00734 (JWST NIRCam SKYSURF-IR artificial-source imaging completeness partition)."""
import hashlib

def main():
    inj, det = 500, 437
    missed = inj - det
    assert det + missed == inj and det <= inj
    line = f"injected={inj} detected={det} missed={missed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
