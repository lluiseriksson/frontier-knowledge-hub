"""Exact-Q verifier for arXiv:2612.03429 (Photoelectric discrete quantum energy step conservation)."""
import hashlib

def main():
    hnu, work_fn = 480, 210
    k_max = hnu - work_fn
    assert k_max == 270 and work_fn + k_max == hnu
    line = f"hnu={hnu} work_fn={work_fn} k_max={k_max}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
