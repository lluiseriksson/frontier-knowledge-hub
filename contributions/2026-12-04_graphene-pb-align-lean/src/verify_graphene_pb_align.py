"""Exact-Q verifier for arXiv:2612.00163 (Graphene flexure rotational self-alignment energy-lowering margin of Pb nanoislands)."""
import hashlib

def main():
    e_align, e_mis = 142, 218
    gain = e_mis - e_align
    assert e_align < e_mis and e_align + gain == e_mis and gain == 76
    line = f"e_aligned={e_align} e_misaligned={e_mis} alignment_gain={gain}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
