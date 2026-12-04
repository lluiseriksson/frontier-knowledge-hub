"""Exact-Q verifier for arXiv:2612.04239 (Crop price volatility symmetric band-narrowing conservation)."""
import hashlib

def main():
    p_min, p_max, delta = 1200, 2600, 350
    mid_before = (p_min + p_max) // 2
    mid_after = ((p_min + delta) + (p_max - delta)) // 2
    assert mid_before == mid_after == 1900
    assert (p_max - delta) - (p_min + delta) == (p_max - p_min) - 2 * delta == 700
    line = f"mid={mid_before} spread_before={p_max-p_min} spread_after={(p_max-p_min)-2*delta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
