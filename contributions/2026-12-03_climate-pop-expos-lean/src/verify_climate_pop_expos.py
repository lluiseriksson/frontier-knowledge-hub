"""Exact-Q verifier for arXiv:2612.00522 (Global climate projection population-exposure decomposition)."""
import hashlib

def main():
    p1, d1 = 1000, 12
    p2, d2 = 1250, 20
    excess = p2 * d2 - p1 * d1
    pop_part = (p2 - p1) * d1
    clim_part = p2 * (d2 - d1)
    assert excess == pop_part + clim_part == 13000
    line = f"e1={p1*d1} e2={p2*d2} excess={excess} pop_part={pop_part} clim_part={clim_part}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
