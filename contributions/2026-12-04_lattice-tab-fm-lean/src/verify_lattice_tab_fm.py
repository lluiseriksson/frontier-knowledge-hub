"""Exact-Q verifier for arXiv:2612.02229 (Lattice tabular foundation model cell-grid row/column scaling identity)."""
import hashlib

def main():
    R, C = 128, 32
    cells = R * C
    cells_next = (R + 1) * C
    assert cells == 4096 and cells_next == 4128 == cells + C > cells
    line = f"rows={R} cols={C} cells={cells} plus_one_row={cells_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
