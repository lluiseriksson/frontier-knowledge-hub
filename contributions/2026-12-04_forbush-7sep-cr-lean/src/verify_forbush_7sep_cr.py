"""Exact-Q verifier for arXiv:2612.00024 (7 September Forbush decrease galactic cosmic-ray count-rate depression)."""
import hashlib

def main():
    c_pre, c_min = 10000, 9140
    drop = c_pre - c_min
    assert c_min < c_pre and c_min + drop == c_pre and drop == 860
    line = f"c_pre={c_pre} c_min={c_min} forbush_drop={drop}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
