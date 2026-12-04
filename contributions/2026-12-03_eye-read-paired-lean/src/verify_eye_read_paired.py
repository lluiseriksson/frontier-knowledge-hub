"""Exact-Q verifier for arXiv:2612.03188 (Paired reader x question 2x2 held-out protocol partition)."""
import hashlib

def main():
    rs, ru, qs, qu = 40, 10, 80, 20
    total = (rs + ru) * (qs + qu)
    four_way = rs * qs + rs * qu + ru * qs + ru * qu
    assert total == four_way == 5000
    line = f"R=({rs},{ru}) Q=({qs},{qu}) cells={total} four_way={four_way}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
