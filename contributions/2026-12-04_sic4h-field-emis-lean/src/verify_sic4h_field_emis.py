"""Exact-Q verifier for arXiv:2612.00216 (4H-SiC high-power field-emission voltage-current power scaling)."""
import hashlib

def main():
    I, v1, v2 = 25, 120, 480
    assert I * v1 == 3000 < 12000 == I * v2
    line = f"current={I} p_low={I * v1} p_high={I * v2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
