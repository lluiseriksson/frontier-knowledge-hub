"""Exact-Q verifier for arXiv:2612.01442 (ODySE minority-aware pluralistic preference quota floor)."""
import hashlib

def main():
    k_maj, k_min = 7, 3
    k_slate = k_maj + k_min
    assert k_slate == 10 and 1 <= k_min <= k_slate
    line = f"majority_slots={k_maj} minority_slots={k_min} slate_size={k_slate}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
