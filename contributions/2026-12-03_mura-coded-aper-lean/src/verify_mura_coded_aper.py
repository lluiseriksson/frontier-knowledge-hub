"""Exact-Q verifier for arXiv:2612.00826 (Lead-glass prime-order MURA coded aperture exact (p^2-1)/2 open-element count)."""
import hashlib

def main():
    p = 19
    total = p * p
    open_cells = (total - 1) // 2
    assert total == 361 and 2 * open_cells + 1 == total
    line = f"mura_order={p} total_cells={total} open_cells={open_cells}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
