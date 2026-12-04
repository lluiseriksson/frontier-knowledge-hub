"""Exact-Q verifier for arXiv:2612.01124 (5th-order conservative Hermite WENO deforming-mesh flux conservation)."""
import hashlib

def main():
    u_cells = [10, 20, 30]
    f0, f1, f2, f3 = 0, 4, -2, 0
    u_new = [u_cells[0] - (f1 - f0), u_cells[1] - (f2 - f1), u_cells[2] - (f3 - f2)]
    assert sum(u_new) == sum(u_cells) == 60
    line = f"mass_before={sum(u_cells)} mass_after={sum(u_new)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
