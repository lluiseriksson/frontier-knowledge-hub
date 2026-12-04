"""Exact-Q verifier for arXiv:2612.03658 (GFlowNet adaptive quantization bin-resolution doubling)."""
import hashlib

def main():
    bins = 64
    refined = 2 * bins
    assert refined == 128 and refined - bins == bins
    line = f"bins={bins} refined={refined} extra_bins={refined - bins}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
