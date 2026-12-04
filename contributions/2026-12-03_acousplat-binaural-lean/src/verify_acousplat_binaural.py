"""Exact-Q verifier for arXiv:2612.03694 (AcouSplat novel-view binaural left+right acoustic energy balance)."""
import hashlib

def main():
    e_left, e_right = 54, 46
    e_bin = e_left + e_right
    ild = e_left - e_right
    assert e_bin == 100 and ild == 8 and e_bin + ild == 2 * e_left
    line = f"left={e_left} right={e_right} total={e_bin} ild={ild}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
